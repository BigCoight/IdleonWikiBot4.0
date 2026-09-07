---
task: 112
bump: minor
format: true
renderer: true
---

## Part 1 — why 73 and not 236

**Nothing was excluded, and there is no list.** `dispatch_by_function` walks all
2,754 definitions the locator finds and keeps whatever `scan` finds branches in;
73 `_customBlock_` functions yield some. The other 163 were never reached, and
measured on 1.21 they split into five reasons that account for every one:

| why nothing was found | functions |
| --- | ---: |
| takes no arguments, so `is_data_function` skips it before `scan` runs | 32 |
| makes no string test against any parameter -- a procedure, not a dispatcher | 115 |
| **dispatches on a parameter that is not the first** | 7 |
| **every branch refused: the guard is a comma-sequence** | 7 |
| every branch is a compound `"key" == e && <something else>` | 3 |

The two in bold are fixed here. The rest are answered rather than fixed: a
function with one body has no branches to name, and a compound guard genuinely
turns on something the key does not settle.

**The brief's "27 dispatch-shaped functions" does not survive measurement.** That
count came from string comparisons in the text, which is not the same as
dispatch keys. `_customBlock_5sec` takes no arguments at all and its 44 "keys"
are chest names compared against `getGameAttribute("ChestOrder")[i]` inside a
loop; `MonsterKill`, `dungeonKill`, `CastAttack2` and `CreateMonster` test no
string against any parameter -- they are straight-line runs of side effects.

### What changed

**The dispatch key is the parameter the branches test.** `NotateNumber(number,
"Whole")` keys on its second argument and `GrowImgInstREAL` on its fifth, and
`scan` read the first and found nothing. Which one it is, is settled by trying
each and keeping the one that explains the most branches -- measured against the
walk itself, not by counting string tests. Counting moves `PetStuff`, which
dispatches on `e` for 29 keys and has more `"..." == t` tests inside those
branches' bodies, and loses all 29.

**A statement the minifier folded into a guard is kept, not refused.** The comma
operator turns `DummyList2 = i; if ("NPCshop" == e)` into `if ((DummyList2 = i,
"NPCshop" == e))`. A sequence's value is its last element, so the branch is
taken and the earlier elements ride down to it as a prelude and are rendered as
the statements they were written as. Refusing them cost 33 branches in seven
functions that then rendered nothing at all.

**1,499 rules -> 1,578, and 78 refusals -> 52.** Nothing was lost: the same
bundle deciphered either side gives **all 1,499 existing rules byte-identical**,
formula, calls, state and inputs alike, and 79 new ones.

| gained | | | |
| --- | ---: | --- | ---: |
| `GrowImgInstREAL` | 24 | `InputsTxtAndNUM` | 3 |
| `AFKgains` | 10 | `TaskProgress` | 3 |
| `SkillStats` | 9 | `CalcAwayKills` | 1 |
| `RNGitemdrop` | 8 | `ColosseumAction` | 1 |
| `skillstats2` | 7 | `FishingToolkit` | 1 |
| `GetSetBonus` | 4 | `HourlyKillRate` | 1 |
| `NotateNumber` | 4 | `Player`, `givReward`, `mapToList` | 3 |

`AFKgains` is the AFK rates, `RNGitemdrop` the drop paths, `GetSetBonus` the
equipment sets -- the three the brief named.

### The UI boundary, decided

**Rendered and marked, not filtered.** 41 rules across five functions now carry
what they draw, from `overrides/names/logic_kinds.toml` with the evidence
beside each: `GrowImgInstREAL` (24 easing curves), `fontorealz` (11),
`NotateNumber` (4), `FontyType`, `AdjustImgInst`. Thirteen of those were
already in the corpus and unmarked.

Marked rather than dropped because the boundary is not clean -- `setAnimation`
is what tells us a building is a shop -- and a dropped rule is invisible to the
next reader while a marked one is still on the page with the sentence they need
to skip it.

**Three engine rules stay, by decision.** `Oi.create("contrast")` is an image
colour matrix, `ne.createPolygon("MbsWireframe")` is Box2D geometry, and
`mapToList(map, "keys")` is a Haxe helper. They reach the corpus because it is
defined by shape rather than by the author's `_customBlock_` marker, and
`extract/locate.py` argues at length for a complete inventory over a list
someone has to remember to keep. Three of 1,578, recorded in `logic_kinds.toml`
as what they are.

### Verdict on stage B — worth a task, and it is the biggest thing left

**60 functions the game's own code calls from 936 sites in the rendered corpus
have no page.** They are the most-cited names in it:

```
Talent 100 · StampBonus 81 · Companions 74 · EtcBonus 69 · ArcadeBonus 61
CardBonus 59 · AchieveStatus 43 · getbonus2 40 · MainframeBonus 38 · MealBonus 34
```

A reader following `Companions(148 = Glowfish)` reaches a name with nothing
behind it, and does so 74 times. The work is one rule per function, named by the
function, which is a mode the pipeline does not have -- and **32 of them take no
arguments and are skipped as data sections before anything looks at them**,
which is its own decision to make: `_customBlock_CritChance()` has no parameters
and is not a data section.

### Verdict on stage C — real, and not next

`_event_*` is 462 definitions and 11.27 MB, and **the locator cannot see one of
them**: they are object properties (`_event_KILL:function(e,i,s){...}`) and
`find_definitions` matches only `owner.name = function`. So the reach is a small
change to `locate.py` and the consequence is not small -- it is nearly half the
bundle, most of it drawing, arriving at once into a corpus that has just been
shown to have no filter. Stage B first: it is bounded, it is what rendered rules
already point at, and it settles the one-rule-per-function mode that stage C
would need anyway.

## Part 2 — the invariant 99 did not reach

**`manifest.json` no longer records where the file was.** `ExtractionReport.source`
held the absolute path of the bundle, which made it the one artefact that is not
a function of its inputs -- the same bundle derived in two checkouts gave two
manifests. It is removed rather than replaced: the archive is content-addressed
and `sha256` is already there, and any provenance at all would differ between a
live capture and a re-derivation of the same build.

Nothing read it. The one reader, `store/capture.py`, uses it in a message about
manifests too old to have a hash, reads it with `.get(...)` and still finds it
on the old manifests that have it.

**99's standing test could not have caught this and now does not have to.** Both
its processes run from one `REPO_ROOT`, so a field holding a path agrees between
them; the docstring's "one thing derivation is not pure in, and it is on
purpose" is gone, and a direct assertion that a manifest holds no path from the
machine that wrote it is in its place.

**One capture's work is done once.** A run that finds a build of the same
capture already in flight watches it instead of starting its own 145 seconds,
and reports the other run's own step so the app shows progress rather than a
spinner. `core/store/rederived_follow.py`.

It is deliberately weaker than a lock, which 99 ruled out and which is still the
wrong answer. Nobody is refused, a run never waits on itself, and a follower
whose leader really has stopped builds it after all. Liveness is a heartbeat
file a thread touches once a second, never a process id: pids are reused, and
`os.kill(pid, 0)` on Windows is implemented with `TerminateProcess`, so asking
whether a process is alive would end it.

**Both of its numbers were wrong first, and running it is what said so.** The
first pair measured had the follower announce that it was waiting and then give
up 11.8 s later -- *"the other run stopped without finishing"* -- with the
leader alive beside it. Two causes, both found by measurement rather than
reasoning:

* **A five-second window is shorter than the work it watches.**
  `tree_sitter.Parser.parse` over the 25 MB bundle is one C call that holds the
  GIL for **6.5 s and lets the beat thread tick once**, and the pipeline parses
  twice. `STALE_AFTER` is 30 s, which is that measurement with room, not a
  guess.
* **One failed read is not an answer.** The next pair gave up at **1.3 s** with
  a 30 s window: a beat being rewritten can come back unreadable, and the entry
  check sampled once. The write is now atomic -- written aside and renamed over
  -- and a follower needs `GONE_AFTER` (2 s) of *consecutive* silence before it
  concludes anything. Looking again costs a quarter of a second; being wrong
  costs 145.

So the bound is 30 + 2 seconds: a follower whose leader really died spends
**198 + 32 = 230 s** against the **253 s** two runs take side by side today.
Following is faster than duplicating even in the case it gets wrong.

## Part 3 — update's reporting

**The root comes from the writer.** `_wiki_pages` computes it with `folder_of(...,
Tree.CHANGES)` and now returns it; `UpdateResult.wiki_root` carries it. The
reporter took the first page's parent, which is that page's *category* -- a
changelog page is filed `<Category>/<Repo>.txt` -- so page one gave
`changes/Arcade` and the first page in any other category raised. 1.21 spanned
eight categories and 24 pages, every one of them written correctly first.

**On the exit code, the brief's claim did not reproduce.** Measured: an
unhandled failure in the reporter leaves `python -m idleonwikibot` with **exit
1**, not 0 -- `main()` never returns, so `SystemExit(main())` never runs. It is
1 rather than 0 through this entry point whatever the fault. What is added is
deliberate rather than incidental: the reporting section is caught and returns
**3**, with the reason, because the capture is not what failed. A person reading
0 goes away happy and a person reading 2 goes looking for a capture that is
fine; both send them somewhere wrong about a run whose work is on disk.

**A half-extracted build skips and says what was missing.** `_manifest.json` is
written by `extract` *after every pass*, so a directory holding one has been
through the whole pipeline -- that is the marker, and it already existed. The
fixture now looks for it instead of calling `is_dir()`, then checks the sections
the manifest recorded as `extracted` against the files on disk and names the
first three that are absent. Sections recorded `empty` or `failed` have no file
by design and are not looked for.

## What was measured

**`format: true`.** `_rules.json` gains a `draws` key on the 41 presentation
rules -- absent rather than empty on the other 1,537, so an archived capture
does not read as wholly changed -- and gains 79 rules. `RuleRecord.from_json`
reads a record without the field, and a rule saved as bare text, exactly as
before.

**`renderer: true`, and it is the corpus rather than the rendering.** Every one
of the 1,499 existing rules is byte-identical: the same capture deciphered on
`main` and here differs in 79 added rules and in 13 already-rendered rules
gaining their presentation mark, and in nothing else. The counter still has to
move, because a capture stored at 1,499 rules compared against one at 1,578
reports 79 rules as the game's work.

**Timings, alone and beside**, on 1.20d, re-derived from the archived bundle:

| | leader | second run | builds | written |
| --- | ---: | ---: | ---: | ---: |
| one run, nothing beside it | **198.3 s** | -- | 1 | 124 MB |
| two runs, before this (both build) | 208.7 s | **210.4 s** | 2 | 248 MB |
| two runs, after this (one follows) | 215.9 s | **206.0 s** | **1** | **124 MB** |

The second run is started ten seconds after the first, which is the sequence
this is about -- a `changelog` typed in a terminal, and the app opened to watch
it. The follower's own log is the point of it:

```
[follower   0.0s] another run is already re-deriving this build, so this one waits
[follower   0.0s] the other run is 1.20d: extracting the archived bundle
[follower 149.5s] the other run is 1.20d: exporting
[follower 167.3s] the other run is 1.20d: deciphering logic
[follower 206.0s] the other run finished it, reading what it wrote
```

It finishes when the leader does, having shown the leader's own stages the whole
way, and **the second 124 MB and the second 200 seconds of pipeline are not
spent at all**.

**Tests 3,308 -> 3,360** in this worktree, measured by stashing, and no test
was removed. Six existing ones were updated by this task, each because this task
changed what they were about:

* `test_a_guard_that_assigns_before_it_tests_refuses_the_branch` stated the rule
  that is now reversed. It states the new one, under a new name, keeping the
  worry it was written for -- the assignment must not be lost -- and asserting
  that it is carried instead of that the branch is refused.
* Three stand-ins for `_wiki_pages` return its root as well as its pages.
* The test that read `update.run` for the page listing reads `update.report`,
  with a second beside it for where the root comes from.
* `test_two_builds_of_one_capture_leave_one_builds_work` passes `rebuild=True`,
  so neither run follows the other. Without it, following makes the test pass by
  never having two builders at all -- and the swap is what it is there for. Its
  reader thread also caught the entry being renamed mid-read and raised in a
  thread; that race is its own and predates this, but this task's timing is what
  surfaced it, so it is fixed here.

## Residue

`.claude/tasks/a-wrapped-rule-line-loses-its-indent.md` -- `report._wrap_line`
drops the indent of the first line of any wrapped indented line. **Reproduced on
`main` with no bundle involved**, so it is not from this task; it is the console
view only, and rendering `AFKgains`'s 33 KB branches is what made it visible.
