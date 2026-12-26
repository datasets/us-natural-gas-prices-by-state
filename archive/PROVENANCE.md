# Provenance

Four workbooks behind the EIA's natural gas price tables, from https://www.eia.gov/dnav/ng/xls/, gzipped, release of 30 November 2026. PRS is residential, PCS commercial; `_m` is monthly, `_a` annual.

- `ng_pri_sum_a_epg0_pcs_dmcf_a.xls.gz` (sha256 883babda3e66aee0260af53954f17bdf3e76e3a4ff2bbcfe16a7a58e2ee62c7b)
- `ng_pri_sum_a_epg0_pcs_dmcf_m.xls.gz` (sha256 6a66d5f56046ec65b9ff4eaefd7bfb0d7cf2f34e4391f24e266e11db1e7ebca6)
- `ng_pri_sum_a_epg0_prs_dmcf_a.xls.gz` (sha256 c57ce555f60ad127715fee1c8ac4fbcd475a72e57d2ea8385acd3d16408d55e2)
- `ng_pri_sum_a_epg0_prs_dmcf_m.xls.gz` (sha256 883dfb625c7159169bbafb96fd00c907a3901142b2a262342e01b7c043fd8446)

Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are a snapshot; the scheduled job updates `data/` only.

Licence (https://www.eia.gov/about/copyrights_reuse.php): US government publications are in the public domain and not subject to copyright protection; the EIA asks to be credited with the date.

Changes made: started in 1989, the first year with monthly figures for every state; the two kinds of user put side by side, one row per area and period. No price altered. The inflation comparison in the README uses the consumer price index in https://datahub.io/core/cpi-us (yearly averages; October 2025 is missing there).
