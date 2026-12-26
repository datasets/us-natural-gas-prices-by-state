US homes paid $15.23 per thousand cubic feet of natural gas in 2025, 41% more than in 2020. After inflation the rise is about 14%. Homes in Massachusetts paid $25.22, over three times as much as homes in Idaho. This dataset has the price of natural gas for homes and for businesses in every state, by month and by year since 1989.

## What stands out

- **Massachusetts had the biggest rise from 2020 to 2025**, at 71%, just ahead of Texas at 68%. Alabama had the smallest, at 11%.
- **The highest yearly average in dollars was $15.40, in 2023.** After inflation, the peak was 2006: about $22 in 2025 money.
- **Idaho is the cheapest state** at $7.69, then Montana and North Dakota.
- **Hawaii pays by far the most**, $52.38.
- **Businesses pay less than homes**: $10.92 on average in 2025.

## Data

- `data/annual.csv`: one row per state and year.
- `data/monthly.csv`: one row per state and month.

Prices are in US dollars per thousand cubic feet. That is about 10 therms, the unit on many gas bills, so $15 is about $1.50 a therm. Both files also have rows for the United States and Washington, DC. A blank, or a state with no row for a month, means the EIA gives no figure.

## Caveats

- **Do not compare a summer month with a winter month.** The price is the whole bill, [fixed charges and taxes included](https://www.eia.gov/naturalgas/monthly/pdf/appendix_a.pdf), divided by the gas used. Homes use little gas in summer, which is our explanation for the high summer prices: $27.05 in August 2026 against $13.96 in January. Compare the same month in different years, or use the yearly file.
- **Not adjusted for inflation.**
- **Few homes in Hawaii use gas**: [under 30,000 in 2025](https://www.eia.gov/dnav/ng/ng_cons_num_a_EPG0_VN3_Count_a.htm). Florida has about 1 million, against 1.6 million in Massachusetts.
- **It is what customers paid, not the market price.** For that, see [natural gas prices](https://datahub.io/core/natural-gas).
- **Prices do not cover all the gas sold.** In many states they leave out gas bought from someone other than the local utility. Business prices covered 65% of the gas US businesses used in 2025. The EIA changed which sellers it counts in several states between 2008 and 2011.
- **Months in 2026 are preliminary and incomplete.** Florida has none. Counting Florida, home prices are missing for three to 13 states or areas each month, most of them in September. Wyoming, Nebraska and New York have gaps in 1995 or 1996.

## Source and licence

US Energy Information Administration, [Natural Gas Prices](https://www.eia.gov/dnav/ng/ng_pri_sum_a_EPG0_PRS_DMcf_a.htm), release of 30 November 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We put home and business prices side by side.

See also [US electricity prices](https://datahub.io/core/us-electricity-prices) and [US heating oil and propane prices](https://datahub.io/core/us-heating-oil-propane-prices).

## Upkeep

Updated monthly: the EIA publishes at the end of each month, with figures for two months earlier, and a job fetches and checks them. Figures quoted here and in the chart text are as of the November 2026 release.
