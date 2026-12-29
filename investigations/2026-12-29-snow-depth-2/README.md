# Filtering out trace snowfall hid Central Park’s deepest morning reading

One column covers a day. The other shows the ground at 7 a.m. I found a second trap: filtering out trace snowfall hides January’s deepest morning reading.

![Comparison of Highest morning depth (inches) by January filter](chart.png)

On January 26, 2026, Central Park recorded 9 inches on the ground at 7 a.m. Only a trace of new snow fell that day. A filter that requires a number in both columns drops the 26th, along with the highest reading of the month.

| January filter | Days | Highest morning depth (inches) |
| --- | --- | --- |
| Both columns numeric | 26 | 8 |
| Depth numeric | 29 | 9 |

[Download the table](results.csv)

## How to reproduce it

I checked all 31 January 2026 dates for NOAA station USW00094728. In the daily CSV, I used SNOW and SNWD in millimetres, checking their measurement flags for T and quality flags for failures. Five dates had a trace in at least one field. I compared the 26 numeric pairs in Python and checked counts and maxima in SQLite, then checked the inch values against NOAA’s January form and the timing against the NWS CF6 header. Both exceedances survived requiring a gap greater than 14 mm to allow for rounding.

## Limits

These reports share station observations. The CF6 is preliminary. Its 12Z label supplies the depth time, not the generic precipitation time on the NOAA form. Neither the difference between columns nor the next day’s reading tells us how much snow melted or settled, or establishes a measurement error.

## Sources

- [January NWS Central Park CF6 archived by Iowa State](<https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?dir=20260202&pil=CF6NYC>)
- [NOAA January observation form in inches](<https://www.ncei.noaa.gov/access/services/data/v1?dataset=daily-summaries&endDate=2026-01-31&format=pdf&startDate=2026-01-01&stations=USW00094728>)
- [NOAA Central Park daily data](<https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/USW00094728.csv>)
- [National Weather Service snow measurement guidelines](<https://www.weather.gov/media/coop/Snow_Measurement_Guidelines-2014.pdf>)

Grainwake Lab · 2026-12-29
