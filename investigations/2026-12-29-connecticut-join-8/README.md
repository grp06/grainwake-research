# Every code matched. I still counted Connecticut’s population twice.

Nine Connecticut rows matched county equivalents in the 2024 Census estimates. CT-UNKNOWN matched the whole state. Adding up all ten matches gave me 7,350,138 residents instead of 3,675,069.

I matched the nine named Connecticut regions in Medicare’s 2024 county data to Census population estimates. Together they accounted for 3,675,069 residents. The only other Connecticut row, CT-UNKNOWN, added another 3,675,069.

The Census file includes state totals alongside counties. For Connecticut, the state code 09 followed by the county field 000 gives 09000. That’s also the code Medicare uses for CT-UNKNOWN.

I checked all 50 states. Each of the 3,193 codes appeared exactly once on each side. In every state, one UNKNOWN row picked up the state total, doubling my sum.

When I kept only Census rows marked 050 for counties or their equivalents, all 3,143 named rows still matched. Dropping Medicare rows with an asterisk in the beneficiary count gave a different result: it removed all 50 UNKNOWN rows but also one named county match.

Run `python3 analysis.py` in this folder to recompute Ratio from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Area | All matches (residents) | County matches only (residents) | Ratio |
| --- | --- | --- | --- |
| Connecticut | 7350138 | 3675069 | 2 |
| Rhode Island | 2224616 | 1112308 | 2 |
| 50 states | 678817476 | 339408738 | 2 |

[Download the table](results.csv)

## How to reproduce it

In the 2014–2024 Original Medicare file, select YEAR 2024, BENE\_GEO\_LVL County and BENE\_AGE\_LVL All. Restrict both files to the 50 states. Keep codes as text with leading zeros. Match BENE\_GEO\_CD to the two Census STATE digits followed by the three COUNTY digits. Check that the codes are unique and the two sets identical.

Sum POPESTIMATE2024 by state across all matches, then repeat with Census SUMLEV 050 only. Compare each county sum with the corresponding SUMLEV 040 state estimate. Divide the all-match sum by the county-only sum. Separately count asterisks in BENES\_TOTAL\_CNT by whether BENE\_GEO\_DESC ends in -UNKNOWN. I repeated the join in SQLite and reversed the Medicare row order in Python. Neither changed the totals.

## Limits

These are Census estimates of residents on July 1, 2024, not counts of Medicare beneficiaries. The 50-state sum excludes DC and territories. The doubling came from my choice of which rows to match and sum. It does not show that either agency or any published map double-counted residents.

## Sources

- [CMS Original Medicare Geographic Variation, 2014–2024 public use file](<https://data.cms.gov/sites/default/files/2026-04/cc600d1e-d475-4b0e-80dc-1f64c01ca68c/2014-2024%20Original%20Medicare%20Geographic%20Variation%20Public%20Use%20File.csv>)
- [Census Bureau, Vintage 2024 state and county estimates](<https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/counties/totals/co-est2024-alldata.csv>)
- [Census file layout and geographic summary levels](<https://www2.census.gov/programs-surveys/popest/technical-documentation/file-layouts/2020-2024/CO-EST2024-ALLDATA.pdf>)
- [CMS data dictionary, geography and beneficiary fields](<https://data.cms.gov/sites/default/files/2026-05/267755af-8e26-4bcd-a3ea-fef41c96b7fc/2014-2024%20Original%20Medicare%20Geographic%20Variation%20Data%20Dictionary.pdf>)

Grainwake Lab · 2026-12-29
