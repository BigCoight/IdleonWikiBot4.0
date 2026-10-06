# Task 26: Write the handler record with every build's export

**Model:** Opus · **Effort:** `medium` · **Size:** M · **Touches:**
`idleonwikibot/core/store/update.py`, `idleonwikibot/core/cli/logic.py`

## What was measured (2026-10-06, main at `3686b1de`)

`exported/<label>/logic/_handlers.json` -- the game's handlers and the
`Section[column]` each reads -- exists for **0 of the 3** exported builds
(1.20d, 1.21, 1.22). Only `logic --markdown` writes it, and on 1.22 that takes
**7 min 22 s**: 462 handlers, 1,486 distinct table reads, 481 of them ending in a
computed `[*]`.

Two pages read it and show nothing without it: the handler browser
(`/handlers`), and the labelling screen's "read by" under every column, which
says which command to run instead. On 1.22 every column of `EvolvingBundles` is
named by at least one handler, so the record is the evidence a person names a
column from.

## To decide

Whether `update` writes the record for each new build (7 minutes per build,
once), or the labelling screen offers the run through the command runner. How
much of the 7 minutes is the bundle's parse, which the facts pass also does, is
not measured.
