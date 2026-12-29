# Who said YES? Two opposite answers produced the same caption file

On two FFmpeg builds, I reversed the speakers in WebVTT voice tags and got byte-for-byte identical SRT files. When I typed the names into the captions, the exports stayed distinct.

In one caption file, A said YES and B said NO. In the other, B said YES and A said NO. I kept the words and times fixed and changed only the names in the WebVTT voice tags.

Both SubRip (SRT) exports said YES at 1–2 seconds and NO at 3–4 seconds. Neither named a speaker. Converting back to WebVTT didn’t bring the names back.

I tried skipping SRT. Re-encoding directly to WebVTT also lost the names. Copying the WebVTT subtitle stream without re-encoding kept them. The table counts distinct files within each pair: 1 means the files were identical, 2 means they differed.

With the names in the caption text, one SRT file read “A: YES” and the other read “B: YES” at 1–2 seconds.

| Stage | Voice tags: distinct files | Typed names: distinct files |
| --- | --- | --- |
| Original WebVTT | 2 | 2 |
| SRT export | 1 | 2 |
| Back from SRT | 1 | 2 |
| WebVTT re-encode | 1 | 2 |
| WebVTT stream copy | 2 | 2 |

[Download the table](results.csv)

## How to reproduce it

I made two WebVTT files with closed voice spans around YES at 1–2 seconds and NO at 3–4 seconds, assigning A then B in one file and B then A in the other. I repeated the pair with the speaker letter, colon and space as plain text instead of voice tags.

For each input I encoded SRT, encoded that SRT back to WebVTT, and separately tried direct WebVTT encoding and WebVTT stream copy from the original. I compared whole files byte for byte within each pair at each stage and checked both cue times and text. I also parsed all eight SRT exports by interval in Python.

I ran the test separately with FFmpeg N-47683-g0e8eb07980-static and FFmpeg 5.1.4 in single-thread WebAssembly core 0.12.10. Each build gave the counts shown.

## Limits

Synthetic captions on two builds, not a playback test or a claim about all converters. The names disappeared rather than changing places. The WebAssembly logger reported Aborted() despite zero return codes and complete outputs. The native run independently gave the same results.

## Sources

- [W3C WebVTT specification, voice spans](<https://www.w3.org/TR/webvtt>)
- [FFmpeg documentation, stream copy and encoding](<https://ffmpeg.org/ffmpeg.html>)
- [FFmpeg WebAssembly overview, core and libraries](<https://ffmpegwasm.netlify.app/docs/overview>)

Grainwake Lab · 2026-12-29
