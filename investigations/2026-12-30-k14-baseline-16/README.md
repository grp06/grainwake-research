# California’s school funding floor rises 1.1% or falls 3.2% depending on the starting point

California’s projected 2027–28 funding floor for schools and community colleges is $1.4 billion above the original 2026–27 estimate but $4.3 billion below the revised one.

The Legislative Analyst’s Office estimates a 7.88% statutory cost-of-living adjustment for 2027–28. That rate applies to eligible programs. It doesn’t measure growth in the Proposition 98 minimum guarantee. The California School Boards Association reports that ongoing funding would cover about three quarters of the adjustment.

I held the 2027–28 forecast at $129.5 billion and changed just the starting point. For a year-to-year comparison using November’s estimates for both years, use the second row. The first row answers how much more the forecast provides than the June budget anticipated for 2026–27.

The LAO also reports a $2.7 billion drop. That compares two forecasts for the same year, 2027–28.

Run `python3 analysis.py` in this folder to recompute Change (%) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| 2026–27 estimate | 2027–28 ($B) | 2026–27 ($B) | Change (%) |
| --- | --- | --- | --- |
| June budget | 129.5 | 128.1 | 1.1 |
| November revision | 129.5 | 133.8 | \-3.2 |

[Download the table](results.csv)

## How to reproduce it

Add the 2026–27 General Fund and local property tax amounts in EdBudget 1131: $92,931 million plus $35,140 million gives $128.071 billion. Round to $128.1 billion. Check that the LAO’s $5.7 billion upward revision brings that to $133.8 billion. Use the November levels reported by the California Consortium for Independent Study. Divide the dollar change by each starting value and round the percentage to one decimal.

## Limits

These are estimates of a combined funding requirement, not actual spending or individual district allocations. Both signs survive moving each rounded amount by $50 million in either direction.

## Sources

- [LAO fiscal outlook, Schools and Community Colleges](<https://lao.ca.gov/reports/2026/5214/2027-28-Fiscal-Outlook-111826.pdf>)
- [LAO EdBudget: minimum guarantee components](<https://lao.ca.gov/Education/EdBudget/Details/1131>)
- [CCIS: November guarantee levels](<https://ccis.org/budget/californias-2027-28-fiscal-outlook-what-it-means-for-education-funding>)
- [CSBA: cost-of-living adjustment coverage](<https://blog.csba.org/lao-2027-28-fiscal-year-outlook>)

Grainwake Lab · 2026-12-30
