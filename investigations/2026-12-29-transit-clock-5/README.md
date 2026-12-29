# My 8 a.m. train moved to 7. The trip still took 30 minutes.

I tested a mock New York timetable on every date in 2026. Counting elapsed seconds from midnight got the trip length right all 365 days but the departure time right on only 363.

On November 1, my fictional train ran from 7 to 7:30 a.m. instead of 8 to 8:30. On March 8 it ran from 9 to 9:30. A test that checked only the length of the ride would have missed both shifts.

The GTFS transit schedule standard measures stop times from local noon minus 12 hours. On the Sunday the clocks went back, 13 hours passed between midnight and noon in New York. Counting eight hours from midnight landed at 7 a.m. Counting back four hours from noon landed at 8.

Both ends of the trip shifted together. The table shows the local departure hour on the two clock changes and the Sundays either side of the November change.

Run `python3 analysis.py` in this folder to recompute Shift (hours) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| 2026 date | Midnight method (hour) | GTFS (hour) | Shift (hours) | Ride either way (min) |
| --- | --- | --- | --- | --- |
| March 8 | 9 | 8 | 1 | 30 |
| October 25 | 8 | 8 | 0 | 30 |
| November 1 | 7 | 8 | \-1 | 30 |
| November 8 | 8 | 8 | 0 | 30 |

[Download the table](results.csv)

## How to reproduce it

For each 2026 service date in America/New\_York, use a departure of 08:00:00 and arrival of 08:30:00. Convert local noon to UTC and subtract 12 hours. Add 28,800 and 30,600 seconds to that instant. Repeat from local midnight converted to UTC. Compare the instants, convert back to local time and measure elapsed trip length. I checked Python zoneinfo against Chromium Date using milliseconds, including a direct subtraction of 240 and 210 minutes from noon. Both agreed across all dates. I checked the transition dates against NIST.

## Limits

Synthetic stop times in one time zone. I tested adding elapsed seconds, not setting a clock directly to 8 a.m. I did not test a real agency feed, app, overnight trip or train performance.

## Sources

- [GTFS Schedule reference: Time and stop\_times.txt](<https://gtfs.org/schedule/reference>)
- [NIST: Daylight Saving Time Rules for 2026](<https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst>)

Grainwake Lab · 2026-12-29
