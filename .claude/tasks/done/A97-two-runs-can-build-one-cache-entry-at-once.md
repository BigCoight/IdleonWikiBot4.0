# Task A97 — Two runs can build one cache entry at once

**Seen 2026-09-06** while verifying task A88, and not caused by it.

`core/app/runner.py` holds one run at a time, and that lock is **the app's**. A
`changelog` typed in a terminal does not take it and is invisible to it. So:

* a terminal `changelog 1.20d 1.21 --rebuild` was running;
* the app was opened on the same pair, found no servable cache entry -- because
  the terminal run had just removed it -- and started its own
  `changelog 1.20d 1.21 --no-markdown` through the runner;
* both processes then extracted, exported and deciphered into
  `generated/cache/rederived/84cff975ded2/` at the same time.

Both runs finished, and the entry that resulted is whichever file each process
wrote last. Nothing detects that: `_complete` sees four artefacts and `_stale`
sees a stamp with the right counters, so a mixed entry is served as though one
run made it. A torn read is possible too -- one process reading a file the other
is part way through writing.

## Why it is reachable now

Two terminals could always do this. Task A88 made the app a third initiator, so
the ordinary case -- run it in a terminal, look at the app while it works -- now
reaches it. The app half is safe against itself (`runner.claim` refuses a second
app run and says what is already going); it is the terminal that is invisible.

## The shape of a fix

Build into a sibling of the entry and move it into place when it is whole:
`<hash>.building-<pid>`, then remove the entry that is there and rename. A
rename within one filesystem is cheap even at 124 MB, no reader ever sees a
half-written entry, and a run that dies leaves a directory that is obviously not
an entry rather than a plausible one. `store.rederive._run_pipeline` and
`rederive` are the two functions involved, and `_remove_entry` already exists to
clear what the rename replaces.

An exclusive lock on the entry directory is the other option and is worse here:
the second run would have to either wait five minutes or refuse, and refusing is
what the page is trying not to do.

This was left out of task A88 deliberately -- it changes how the cache is written
rather than when, which is a decision of its own.
