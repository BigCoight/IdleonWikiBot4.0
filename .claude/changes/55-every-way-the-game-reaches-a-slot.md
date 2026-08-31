---
task: 55
bump: minor
format: false
renderer: false
---
- **`save.TowerInfo[9..17]` is named** -- Pulse Mage, Fireball Lobber, Boulder
  Roller, Frozone Malone, Stormcaller, Party Starter, Kraken Cosplayer, Poisonic
  Elder, Voidinator -- from the bundle rather than from anybody's transcription,
  and the developer question list no longer asks what that run of slots is.
- **A new evidence class: the paired index.** The game reads a save slot and a
  shipped table's row **at the same index inside one expression**, which says the
  container is indexed by that table's rows. 28 alignments over 390 sites on
  1.20d, and where the table's first column identifies its rows, **653 slots take
  a name across 14 containers**. All `proposed`; nothing binds.
- **Corroborated by four real cloud saves**, which the bundle did not produce: 26
  of the 28 alignments are consistent, **13 of them exact** -- AchieveReg 420 of
  420, MapBon 327 of 327, StatueLevels 32 of 32 -- three are refuted at the tail
  and those slots are left unnamed. 630 names at 0.9, 23 at 0.7.
- **The game reaches a slot two more ways, and 81.0% of its subscripts now reach
  a named slot**, from 78.7%. A loop with literal ends fixes its variable, and a
  local can hold a container; every subscript that still cannot be followed is
  counted with the reason, 8,998 of them for sitting in no loop that fixes
  anything.
- **"Read and never written" was three answers under one number.** Of 849 slots:
  119 are written after all, inside a loop or through a local; 539 are in a
  container written at some other index; and **191 -- not 849 -- are the ceiling**
  where the server fills the container and no code will ever say what is in it.
- **Two of the three access paths the work set out to follow are much smaller
  than their site counts.** `gameAttributes.h.X` is 14,206 sites and reaches no
  numbered slot at all: every one assigns the whole container. The aliased path
  is 9,268 bindings and 196 subscripted uses that resolve.
- **A run of slots a loop walks is a subject in its own right**, and the bundle
  states 204 of them against the 7 the deciphered corpus does -- closing a blind
  spot that could not be reached by any route keying on a slot read individually.
- **`naming --write-proposals` gives a computed name somewhere to live.** Off by
  default, appends only, never edits an entry a person may have touched, and
  never writes anything but `proposed`. 106 rule inputs and 4 asset families had
  a name and nowhere to put it, so `logic --with-proposals` could not print them
  however it was invoked.
- Every entry now records the **confidence** the route derived, so writing a
  proposal down no longer costs it its place in the review queue.

`renderer: false` is measured. 1.20d's logic rendered by `main`'s code and by
this branch's is **byte for byte identical over all 60 files**, `_rules.json`
included -- every name this task produced is `proposed`, and a proposal reaches a
rendered rule only behind `--with-proposals`, marked `?`. `format: false` follows
from the same measurement plus the diff: no model and no repository is touched,
and `_rules.json` is the only export artefact any of this feeds.

Decision 22 is untouched throughout. This is about supply -- writing a name down
and being able to see it behind a flag -- and not about binding. Nothing here
promotes anything to `confirmed`, and the tempting wrong answer is now in reach
for the first time, because every high-confidence name sits in one list and an
"accept everything above 0.8" would be a single line.
