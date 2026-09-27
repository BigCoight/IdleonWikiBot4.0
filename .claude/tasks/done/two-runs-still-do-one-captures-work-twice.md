# Two runs still do one capture's work twice

**Seen 2026-09-07** while fixing task A99, and not caused by it. Task A99 made the
*entry* safe; it did nothing about the *work*.

A `changelog` typed in a terminal and the app's own run take no lock in common:
`core/app/runner.py:claim` refuses a second **app** run and is invisible to
everything else. So the ordinary sequence -- run it in a terminal, open the app
to watch -- still has both processes extracting, exporting and deciphering the
same archived bundle at the same time.

What has changed is only that the result is now one run's work rather than a
mixture: each builds into `<hash>.building-<pid>-<n>` and the last to finish
renames its own directory into place, and the entry it displaces is removed. So
the second 200 seconds and the second 124 MB are spent and then thrown away.

## Why it is worth a task and not a shrug

* **It is two whole pipelines on one machine**, which is where the wall-clock
  goes: measured on 1.20d, 198 s alone and 253 s with a second run beside it.
* **The second run could have had the answer for nothing.** By the time it
  finishes, the first run's entry is in place, complete and stamped at the
  counters it would itself have written. Nothing looks.
* It is also the last place the two initiators disagree about what is going on.
  Everything else the app does goes through `runner.claim`.

## Two shapes, and neither is the entry lock task A97 ruled out

97's refusal was about locking the *entry directory*, where the second run would
have to wait five minutes or refuse and refusing is what the page exists not to
do. This is about the pipeline instead.

* **Look again before swapping.** After the pipeline and before the rename, ask
  whether the entry now on disk is servable at this code's counters. If it is,
  the run has been overtaken: remove its own build and serve what is there. It
  costs one comparison and no waiting, and it cannot deadlock because there is
  nothing to hold.
* **A claim both initiators can see**, in `generated/`, naming the command and
  its pid, that the app reads to say "already running, watch it" rather than
  starting a second one. Bigger, and it has to answer what a stale claim from a
  killed run means -- which is the question that made 97 prefer the rename.

The first is small and reaches most of the waste. Whether the second is wanted
at all is a question about the app, not about the cache.
