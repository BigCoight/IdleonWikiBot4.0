---
task: 17
bump: patch
format: false
renderer: false
---
- `extract --facts-only` on 1.22: 841 s -> 287 s (the old figure ran beside
  another extraction; the brief's was 746 s). `dialogue` 423 s -> 15 s.
- `place_of` reads each statement chain's `__name__` assignments once per facts
  pass and answers by bisect on the start byte, where each call queried the
  whole chain (0.9 s). The memory is `facts.remembering()`, installed by
  `read_facts` and dropped at its end; outside a pass `place_of` is uncached.
- `dialogue` places each `this._<list>.push(...)` once and shares it between
  the two readers of the pushes.
- `SectionResult.fact_seconds` holds the seconds each fact took, on the
  `_customblocks` result; `extract --facts-only` prints the slowest five.

`format` measured: `_customblocks.json` is byte-identical (`cmp`) between the
old and the new code on 1.22 and on 1.00 (which goes through `normalise`).
`fact_seconds` is in the extraction report only, not in any exported data.
