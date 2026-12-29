# I gave a date checker the wrong month 365 times. It caught four.

In a test of English Quaker month numbers for 1743, 361 wrong dates passed a calendar check.

The Friends library guide gives an example: 7 11 mo. 1742. November looks plausible. But when March counted as First Month, Eleventh Month meant January. The guide reads the date as 7 January 1742/3.

I tested just the month problem. I gave the checker the right January-based year every time, but let it read the Quaker month number as a modern one. In 1743 it rejected April 29 and 30 as impossible February dates, August 31 as June 31, and January 31 as November 31. Every other wrong month slipped through.

In 1744 even April 29 got through. It was a leap year. By 1753 the numbering matched January through December, so all the accepted dates in that control had the right month.

Run `python3 analysis.py` in this folder to recompute Accepted from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Year | Days tested | Rejected | Accepted |
| --- | --- | --- | --- |
| 1743 | 365 | 4 | 361 |
| 1744 | 366 | 3 | 363 |
| 1753 | 365 | 0 | 365 |

[Download the table](results.csv)

## How to reproduce it

For each year enumerate January 1 through December 31 using Python datetime.date. For 1743 and 1744 assign numbers 1 through 12 to March through February in order. For 1753 assign 1 through 12 to January through December. Replace only the month with its number, keeping the January-based year and day. Count invalid dates as rejected. Subtract rejected from days tested. Cross-check by comparing the lengths of each pair of months.

## Limits

Synthetic dates, not a count of mistakes in any register. This checks month and day validity only, not conversion to Gregorian days. The year convention is supplied, not inferred. The Friends guide warns that single years in early March can be ambiguous. The epistle is a 1778 printing consulted via imperfect OCR.

## Sources

- [Quaker calendar research guide, Double-dating before 1752](<https://www.quaker.org.uk/documents/quaker-calendar-lib-guide-2018>)
- [London Meeting for Sufferings, 1751 epistle on numbering months, 1778 printing](<https://archive.org/details/bim_eighteenth-century_the-origin-of-the-names-_society-of-friends-lond_1778>)
- [Swarthmore Friends Historical Library, The Quaker Calendar](<https://www.swarthmore.edu/friends-historical-library/quaker-calendar>)

Grainwake Lab · 2026-12-29
