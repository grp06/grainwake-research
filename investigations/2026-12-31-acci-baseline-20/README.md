# Australia’s spending forecast: why 27.8% and 26.2% belong on different rows

For 2024–25, Australian federal cash payments matched the forecast share of GDP at one decimal place. Accrual expenses came in 0.4 percentage points above their forecast on the displayed figures.

The Australian Chamber of Commerce and Industry’s 2026–27 pre-budget submission compares spending of 27.8% of GDP with a forecast of 26.2%. I could reproduce that 1.6-point gap only by comparing the expense outcome with the payments forecast in the federal budget aggregates.

The distinction matters even in dollars. Cash payments came in A$4.6 billion below the estimate, while accrual expenses came in A$7.3 billion above it. Expenses record costs as they arise, which need not be when cash changes hands.

Run `python3 analysis.py` in this folder to recompute Gap (percentage points) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Measure | Outcome (% GDP) | Budget (% GDP) | Gap (percentage points) |
| --- | --- | --- | --- |
| Cash payments | 26.2 | 26.2 | 0 |
| Accrual expenses | 27.8 | 27.4 | 0.4 |

[Download the table](results.csv)

## How to reproduce it

Find the comparison under Achieve budget sustainability in the submission. In Final Budget Outcome Table 1.2, use the Australian Government general government sector for 2024–25. Compare Outcome with Estimate at 2025–26 Budget, skipping the intervening election outlook column. Subtract the forecast GDP share from the outcome within each row. Check the dollar changes against the Change on 2025–26 Budget column and the forecasts against the revised 2024–25 columns in Budget Paper No. 1, Tables 5.1.1 and 5.1.2.

## Limits

Differences use published shares rounded to one decimal place. Equal displayed shares do not imply equal dollar amounts or identical unrounded ratios. This checks the forecast comparison, not the chamber’s intended measure or its spending target.

## Sources

- [ACCI 2026–27 Pre-Budget Submission](<https://acci.com.au/Common/Uploaded%20files/Smart%20Suite/Smart%20Library/7701c570-62da-4aa3-9312-f882dffeac35/ACCI%20Pre-Budget%20Submission%202026-27.pdf>)
- [Final Budget Outcome 2024–25, Table 1.2](<https://archive.budget.gov.au/2024-25/fbo/download/00_fbo_2024-25.pdf>)
- [2025–26 Budget Paper No. 1, Statement 5](<https://archive.budget.gov.au/2025-26/bp1/download/bp1_bs-5.pdf>)

Grainwake Lab · 2026-12-31
