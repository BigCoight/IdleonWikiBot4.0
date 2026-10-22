# The facts pass and update: faster by fewer walks and more processes

The first design (an index of named pieces, homes per fact, reuse against the
last build, slices read by workers) was measured and dropped: a cold run took
309 s against 231 s serial, an update from 1.22 to 1.23 293 s with 127 facts
read whole (116 because a broad search found a changed method outside their
homes; 52 of them `MenagerieStuff`), and two records differed from the serial
read. The maintainer chose "stop and rethink", then "make it faster with ways
you know".

What was done instead, each step checked byte for byte against unchanged code:

1. Every pattern a pass asks of a whole bundle runs as one query (38 patterns:
   5 s, not 83 s); the asked patterns are kept in
   `generated/cache/whole_bundle_queries.json`. String lookups read an index
   built in the same walk. Python walks of all 10M nodes (aliases, definitions,
   scene bodies, random event loot) became queries.
2. Scene facts visit only calls and assignments.
3. Facts, handlers, fact tracing and repository reads are shared among worker
   processes, each with its own parse; outputs are merged by name.

Measured on 1.23: facts pass 251 s -> 60 s; `update` with the 1.22 comparison
717 s -> 543 s; `facts-history` over 54 builds about 60 min -> 27.7 min.

Not done, offered: a narrower declaration hash so a shared-code edit does not
rerun every fact on every build (faster, but a core change would need `--again`
by hand); a faster shapes engine.
