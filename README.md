US homes paid $15.23 per thousand cubic feet of natural gas in 2025, 41% more than in 2020. Homes in Massachusetts paid $25.22, over three times as much as homes in Idaho. This dataset has the price of natural gas for homes and for businesses in every state, by month and by year since 1989.

## What stands out

- **Massachusetts had the biggest rise from 2020 to 2025**, at 71%, just ahead of Texas at 68%. Alabama had the smallest, at 11%.
- **The highest yearly average in dollars was $15.40, in 2023.** After inflation, gas cost homes more in 2008: about $21 in 2025 money.
- **Idaho is the cheapest state** at $7.69, then Montana and North Dakota.
- **Hawaii pays by far the most**, $52.38.
- **Businesses pay less than homes**: $10.92 on average in 2025.

## Data

- `data/annual.csv`: one row per state and year.
- `data/monthly.csv`: one row per state and month.

Prices are in US dollars per thousand cubic feet. That is about 10 therms, the unit on many gas bills, so $15 is about $1.50 a therm. Both files also have rows for the United States and Washington, DC. A blank means the EIA gives no figure yet.

## Caveats

- **Do not compare a summer month with a winter month.** The price includes fixed charges. Homes use little gas in summer, so each unit looks dear: $27.05 in August 2026 against $13.96 in January. Compare the same month in different years, or use the yearly file.
- **Not adjusted for inflation.**
- **Few homes in Hawaii and Florida use gas**, which is part of why it costs more there.
- **It is what customers paid, not the market price.** For that, see [natural gas prices](https://datahub.io/core/natural-gas).
- **Business prices leave out gas bought from someone other than the local utility** in many states, so they cover only part of the gas businesses use.
- **Months in 2026 are preliminary**, and some states are missing in the newest ones.

## Source and licence

US Energy Information Administration, [Natural Gas Prices](https://www.eia.gov/dnav/ng/ng_pri_sum_a_EPG0_PRS_DMcf_a.htm), release of 30 November 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We put home and business prices side by side.

See also [US electricity prices](https://datahub.io/core/us-electricity-prices) and [US heating oil and propane prices](https://datahub.io/core/us-heating-oil-propane-prices).

## Upkeep

Updated monthly: the EIA publishes at the end of each month, with figures for two months earlier, and a job fetches and checks them. Figures quoted here and in the chart text are as of the November 2026 release.
