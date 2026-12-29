# What a hot day count misses in Central Park

Central Park had 24 days with lows of at least 22°C in both summers. A list of days that reached 32°C would miss 3 of them in 2002 and 19 in 2003.

![Comparison of Days missed by the 32°C filter by Summer](chart.png)

I checked the two summers side by side. In 2002, 21 of those 24 days also reached 32°C. The following summer, just 5 did. Counting hot afternoons alone can hide how often the temperature stayed high all day.

Run `python3 analysis.py` in this folder to recompute Days missed by the 32°C filter from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Summer | Low of at least 22°C | Also reached 32°C | Days missed by the 32°C filter |
| --- | --- | --- | --- |
| 2002 | 24 | 21 | 3 |
| 2003 | 24 | 5 | 19 |

[Download the table](results.csv)

## How to reproduce it

Download NOAA daily observations for station USW00094728. For June through August of each year, verify all 92 dates and blank quality flags for TMIN and TMAX. Count rows with TMIN at least 220, then the subset with TMAX at least 320. Subtract the second count from the first. Temperatures in this file are in tenths of a degree Celsius.

## Limits

The two summers illustrate a difference between measures at one station. The thresholds are illustrative. A daily minimum can occur at any hour. These data do not measure humidity or conditions inside homes.

## Sources

- [NOAA daily data for Central Park](<https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/USW00094728.csv>)
- [NOAA units and quality flags](<https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt>)

Grainwake Lab · 2026-12-29
