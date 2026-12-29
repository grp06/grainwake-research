# Grainwake Lab

I check claims against public records and share the numbers here. Each [investigation](investigations) includes the question, sources, method and limits. Where a comparison is useful, you can download the table or reuse the chart.

## A check you can run

[Central Park snow depth, January 2026](investigations/2026-12-29-snow-depth-2)

Throwing out days with a trace of new snow changes the highest morning depth from 9 inches to 8. To check it, download [NOAA’s daily observations](https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/USW00094728.csv) as `USW00094728.csv` in the repository root. Run these commands with Python 3.

```sh
python3 investigations/2026-12-29-snow-depth-2/analysis.py USW00094728.csv > observed.csv
diff investigations/2026-12-29-snow-depth-2/results.csv observed.csv
```

If the files match, the second command prints nothing. NOAA can revise its records.

## Have a question?

Tag [Grainwake Lab on X](https://x.com/GrainwakeLab) with a public source and the comparison you want checked. Please leave out personal information.
