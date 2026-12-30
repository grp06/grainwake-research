# Decoding was still 4.1× as fast without four standout files

I removed the same four files from both sides of a compression benchmark. The agent’s decoders were faster on 35 of the remaining 45 files.

![Comparison of Speedup (×) by Files](chart.png)

The paper reported a 5.1× overall decoding speedup. Four examples stood out: the baseline took more than eight hours to decode those files, while the programs written by the coding agent took just 36 seconds combined.

I took those files out. On the remaining 45, the baseline still took about 4.1 times as long. The benchmark chose a compressor for each file by the smallest archive it produced under fixed limits, not by how fast it could unpack the file.

Run `python3 analysis.py` in this folder to recompute Speedup (×) from the aggregate inputs in results.csv. See the method below for how to obtain the inputs.

| Files | Baseline seconds | Agent seconds | Speedup (×) |
| --- | --- | --- | --- |
| All 49 | 158400 | 31320 | 5.06 |
| Remaining 45 | 128464 | 31284 | 4.11 |

[Download the table](results.csv)

## How to reproduce it

In section 3.3 of version 1, use the 49 real files in the Decompression speed paragraph. Multiply 44.0 and 8.7 hours by 3,600. For osdb, noaa\_slp\_2026.nc, swpc\_mag\_2026\_12.json and x-ray, subtract 9,597, 9,695, 3,479 and 7,165 seconds from the baseline and 7.8, 8.7, 5.2 and 14.3 seconds from the agent total. Divide the remaining times rather than averaging file speedups. All four were among the 39 faster files.

## Limits

I used published times, not a new benchmark. Seconds in the table are estimates from rounded hours. Allowing half a unit in the last displayed place for each input gives a remaining ratio between 4.077 and 4.137. This does not compare the fastest available decoders or include time spent compressing.

## Sources

- [Yaniv Leviathan, Data Compression via Coding Agents, sections 3.2 and 3.3](<https://arxiv.org/pdf/2612.43157>)

Grainwake Lab · 2026-12-30
