#!/usr/bin/env python3
"""US natural gas prices for homes and businesses, by state, monthly and yearly, from the US Energy Information Administration.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
live = "--offline" not in sys.argv
def workbook(url):
    raw_file = ROOT / "archive" / (url.rsplit("/", 1)[1].lower() + ".gz")
    if live:
        req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
        for i in range(5):
            try: raw = urllib.request.urlopen(req, timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        raw_file.write_bytes(gzip.compress(raw, 9, mtime=0))
    book = xlrd.open_workbook(file_contents=gzip.decompress(raw_file.read_bytes())); s = book.sheet_by_name("Data 1")
    days = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).date().isoformat() for r in range(3, s.nrows)]
    out = {}
    for c in range(1, s.ncols):
        h = re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip(); assert h not in out, ("heading twice", h)
        out[h] = {d: s.cell_value(r + 3, c) for r, d in enumerate(days) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
    return days, out
def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
BASE = "https://www.eia.gov/dnav/ng/xls/NG_PRI_SUM_A_EPG0_{}_DMCF_{}.xls"
KIND = {"home_usd_per_mcf": ("PRS", r"(.+?) Price of Natural Gas Delivered to Residential Consumers \(Dollars per Thousand Cubic Feet\)"),
        "business_usd_per_mcf": ("PCS", r"(.+?) (?:Price of )?Natural Gas (?:Price )?Sold to Commercial Consumers \(Dollars per Thousand Cubic Feet\)")}
STATES = set("Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming".split(","))
for name, freq, period, start, least in (("monthly", "M", "month", "1989-01-01", 23000), ("annual", "A", "year", "1989", 1900)):
    table = {}
    for col, (code, pattern) in KIND.items():
        days, cols = workbook(BASE.format(code, freq)); areas = set()
        for h, t in cols.items():
            m = re.fullmatch(pattern, h); assert m, ("heading or unit changed", h)
            area = {"U.S.": "United States", "The District of Columbia": "District of Columbia"}.get(m[1], m[1]); assert area in STATES | {"United States"} and area not in areas, ("area not understood", area); areas.add(area)
            for d, v in t.items():
                p = d[:7] + "-01" if freq == "M" else d[:4]
                if p < start: continue
                assert .5 < v < 150, ("implausible", area, p, v)
                table.setdefault((p, area != "United States", area), {period: p, "area": area, **{k: "" for k in KIND}})[col] = f"{v:.2f}"
        assert len(areas) == 52, ("areas gone", code, len(areas))
    rows = [table[k] for k in sorted(table)]; us = [r for r in rows if r["area"] == "United States"]; last = us[-1][period]
    assert len(rows) >= least and us[0][period] == start and us[-1]["home_usd_per_mcf"], ("short file", name, len(rows), us[0], us[-1])
    n = lambda p: int(p[:4]) * 12 + int(p[5:7]) if freq == "M" else int(p)
    assert all(n(b[period]) - n(a[period]) == 1 for a, b in zip(us, us[1:])), "a period missing"
    if live: assert (datetime.date.today() - datetime.date.fromisoformat(last if freq == "M" else last + "-12-31")).days <= (150 if freq == "M" else 460), ("source has stopped", last)
    for r in us:   # the US average must lie inside the range of the states
        s = [float(x["home_usd_per_mcf"]) for x in rows if x[period] == r[period] and x["area"] != "United States" and x["home_usd_per_mcf"]]; assert min(s) < float(r["home_usd_per_mcf"]) < max(s), ("US average outside the states", r)
    assert all(float(r["home_usd_per_mcf"]) > float(r["business_usd_per_mcf"]) for r in us if r["business_usd_per_mcf"]), "homes pay less than businesses: columns swapped?"   # homes paid more in every period since 1989
    write(name, rows); print(name, len(rows), "rows to", last, us[-1])
