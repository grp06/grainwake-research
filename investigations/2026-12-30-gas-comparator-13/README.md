# The cheapest gas technology in 2022 cost $336 more per kW than its rival in 2023

Combined cycle averaged $284 less per kW than combustion turbines in 2022 and $336 more in 2023 in EIA’s US natural gas construction data.

I checked what happens if you use the cheapest gas technology each year as a benchmark for a combined-cycle plant. In 2022 you get combined cycle itself. In 2023 you get combustion turbines at $562 per kW instead of combined cycle at $898. Internal combustion engines averaged more than either in both years.

For example, NRG plans two combined-cycle units near Donie, Texas. To look up the historical average for that technology, use the combined-cycle row under natural gas plants by type. The separate table showing turbines inside combined-cycle plants breaks the technology into parts.

Run `python3 analysis.py` in this folder to recompute Difference ($/kW) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Installed | Combined cycle ($/kW) | Combustion turbine ($/kW) | Difference ($/kW) |
| --- | --- | --- | --- |
| 2022 | 722 | 1006 | \-284 |
| 2023 | 898 | 562 | 336 |

[Download the table](results.csv)

## How to reproduce it

Read the capacity-weighted construction cost averages for gas generators installed each year in EIA’s natural gas technology tables. Check 2022 against EIA’s Natural gas article section. Compare each pair with internal combustion engines ($1,677 in 2022 and $1,354 in 2023), then subtract combustion turbine from combined cycle within each year.

## Limits

These are averages for different sets of installations, not minimum bids or a price trend for identical plants. Figures are as reported, without inflation adjustment. NRG describes projected investment, not an itemized cost on a verified matching basis. The table cannot establish a Texas construction premium or a customer payment.

## Sources

- [EIA 2022 installations](<https://www.eia.gov/electricity/generatorcosts/archive/2022>)
- [EIA 2022 natural gas cost summary](<https://www.eia.gov/todayinenergy/detail.php?id=63485>)
- [EIA 2023 installations](<https://www.eia.gov/electricity/generatorcosts/archive/2023>)
- [NRG project announcement](<https://www.nrg.com/en/about/newsroom/2026/46251>)

Grainwake Lab · 2026-12-30
