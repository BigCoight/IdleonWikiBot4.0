# What past workers found while building

**Gotchas, wrong assumptions caught, and defects found in passing.** Read when
you are about to touch something one of them already learned about.

Numbers a subject file already holds are not repeated here — see
`state/logic.md`, `state/assets.md`, `state/port.md`, `state/archive.md`.

---

## The patterns that keep repeating

**Read these first; each one below is an instance.**

1. **A count that reconciles is not a check.** The export renames, and no total
   can see a rename. A report that says six fade frames and writes six is silent
   when all six look identical.
2. **When a comparison reports implausibly much changing, suspect the
   comparison.** 272 of 273 cards changing in one patch is not plausible.
3. **A brief's numbers are a hypothesis.** Roughly half the briefs in this
   project have had a headline figure that did not survive re-derivation, and in
   several the *conclusion* survived anyway.
4. **A plausible reading asserted without checking is the failure mode**, not
   carelessness. It looks like work.

---

## Patch day the second time (1.20c, 2026-08-30)

**The naming scheme named the build with nothing typed, and got it right.**
`update` printed *"named 1.20c: the build states 1.20, which is already
captured, so this is the next hotfix of it"*. Decision 174's first live firing.

**The teasers the brief feared are not in the section the naming reads.** The
brief placed `_back_to_work_on_v1.22` and `_Mobs_coming_next_update_in_v1.60` in
`RANDOlist`, where they would be exactly the strings to produce a confident wrong
`1.22`. **Measured: both live in `PatchNotesInfo`, and `RANDOlist`'s 115 rows
hold one match.** So the scheme is guarded twice over -- by the section it reads
and by the shape it matches -- and `stated_version.py`'s "`PatchNotesInfo` is the
obvious place and the wrong one" is load-bearing, not decorative. Pattern 3: the
brief's premise was wrong and its conclusion survived.

**Two defects, both found only because a bare command was run on a real patch.**

1. **`logic` does not implement Rule 4 and `export` does.** Bare `export` prints
   *"no --version given; using the newest capture: 1.20c"*; bare `logic` exits 2
   looking for `generated/sections/9772dd7f002f`. `resolve.bundle_for` short-
   circuits the bare case -- `resolve(...) if label is not None else (None, ...)`
   -- so it never asks the archive for the newest capture, returns an empty
   label, and `cli/logic.py` falls back to the bundle's short hash. `sections_for`
   (which `export` and `validate` use) does it properly. **It failed loudly and
   read nothing wrong**, and on this machine the installed build *was* the newest
   capture, so the only symptom was the name. On a machine where they differ it
   would read a different build than the one it names.
2. **`sections-diff` prints the manifest's provenance string, not the label it
   was given.** `sections-diff 1.20b 1.20c` answers `Sections: 1.20a -> 1.20c`,
   because `archive/f189f5ea7665/manifest.json` records `version: 1.20a`. The
   other three diffs pass `old.label`; `diff/sections.py:111` passes
   `old["version"]`. Re-derived it degrades further, to a pair of bare hashes.
   **Two typed labels in, a third name out** -- the one place in a patch report a
   reader can read the wrong pair of builds.

**Three numbers on the board were stale and this patch did not move them.**
Sprites were recorded as *219 cut, 610 written, 0 unresolved*; measured today
1.20c gives *216 cut, 590 written, 3 unresolved* -- **and so does 1.20b.** Always
run the previous build before calling a number a regression.

**Nothing that a new build stresses actually broke.** 0 new sections, 0 removed,
**0 newly failing**; `typeGen` problems identical between the builds (32 either
side, and the two lists diff empty); no new `_customBlock_` (237 on both, 57
covered); no sprite sheet arrived without a grid.

## Patch day, and the four diffs

**The diffs work.** Their first live patch: 25 new sections, 0 removed, **0 newly
failing**, 375 new assets, 153 redrawn.

Three things that patch exposed:

**The data diff was contaminated by in-flight work.** It reported
`CardRepo: +1 ~272` — 272 cards with `category: null -> Blunder Hills` — which was
a worker's uncommitted model change, not the game. **Never capture while a port
is in flight.** (Decision 90 is the general fix.)

**The logic diff under-reported.** 73 rules were added; the report said 10. 63
belonged to a new function and were folded into `NEW functions (1)`, which is
right — **but the function's rule count was never printed, so the numbers could
not be reconciled.**

**`tests/test_residue.py`'s corpus was never pinned.** It said *"measured against
the 1.19 bundle"* and asserted `len(rules) == 997`. But `Decipherer(version)` uses
its argument only to select annotation overrides — **the source is the installed
game.** So it always measured whatever Steam had, and the patch failed the build
for no fault of the code, **blocking every worker's step 5.**

---

## Concurrency, in a single working tree

**A split landed while another task was in flight and had to be redone.**
`MASTER_STATE.md` had flagged the seam in advance — *"04 and 10 meet at a seam"* —
and it was real: the other task committed a fourth extraction pass to `main`
partway through, after this worker had read the pre-change file. **Overwriting
would have silently deleted it.** Caught by `git status` before anything was
committed.

**Two tasks' concurrent edits to the same module landed compatible with each
other by luck**, verified by the full suite against the merged tree — **not by
coordination between the two sessions.**

**A shared class changed shape mid-task**, from another worker's edit:
`load_rules` began returning a record rather than a bare string. The dependent
task read one field and could not use the new ones, **because the `_rules.json` on
disk predated them.**

---

## Where a brief was wrong, and the conclusion survived anyway

**The port's denominator was the wrong tree.** Two 3.0 trees are on disk; the gap
is **111 fork repositories, not 78.**

**`ItemRepo` is ~30 repositories away, not ten.** Measured through the closure.

**Task A24's headline figures were reproduced exactly, from a different pass** —
949 distinct written slots, and 22 writes inside a named dispatch branch, arrived
at by intersecting AST write sites with the dispatch table. **That the two agree
is the check that the counting is sound.**

**Named dispatch branches are useless for save slots, and that is worth knowing
before anyone tries.** 1,070 branches carry **22 of 8,077 writes** over 9 slots.
**The strongest naming route this codebase has for shipped tables reaches almost
nothing here**, because the game's rules *read* and its event handlers *write*.

**A first pass with a regular expression under-counted the strongest evidence by
five and a half times.** Looking for `.h.<Name>` in the captured right-hand side
found 35 slots; climbing the access path on the tree finds **192**. It missed
every wrapped write and every one where the name is the container. **Recorded
because the text-slice version *looked* like it was working.**

**Walking the value for names collects four times more noise than signal** —
`engine`, `getGameAttribute`, `asNumber`, `round` alongside the one name that
means something. Only the member chain hanging off a `getGameAttribute` call is
evidence.

**`idleon-efficiency` reads 156 `data.get` keys and only 69 are save keys.** The
other 87 are its own domain-model names. **The mapping deliverable the brief
proposed to derive from that project would have inherited the confusion.** The
game's own serialiser answers it instead.

**Only five of their keys carry legible numeric-index bindings at any scale.**
The rest are read whole and iterated, so there is no index to name. **That is the
real size of the atlas, against a crude estimate of 170 across 28 keys.**

**Their richest source is comments, not field names** — around thirty slots as a
`switch` whose cases are commented in prose, with the index passed to a method
that names nothing. **A field-assignment harvester would have missed all of
them**, which is one reason reading by hand was right.

**Reading by hand caught a contradiction inside their own atlas.** `OptLacc[230]`
is read as a podium count *and* as a boolean unlock, **seven lines apart in one
file.** Left out rather than bound to either.

**Task A35: the save does not buy the coverage the brief expected, and the brief's
reason was wrong.** It said a random environment cannot run a loop because "a
made-up length walks slots that do not exist". Measured: **868 rules run with a
small drawn `len()` and 865 with the real save.** A bound only has to be *small*
to terminate, not real. **What a real save is for is the values being real**,
which is the absurdity sweep's business, not this comparison's.

**Task A37: the brief's largest group was two groups.** It counted 41 rules whose
loop is "not over a range" and called them a rendering job. Ten were counted loops
the page had **annotated**, and the annotation stopped the header ending in the
colon the reader finds it by — a checker fix. Of the 31 real ones, `while`
unlocked 6. **Right about the shape and wrong about the size.**

---

## Defects found in our own already-shipped code

**`Monster.name` was `TitleText`**, which damaged **34 of 398 names**: `TV` →
`Tv`, `RIP Tide` → `Rip Tide`, every `Chest(W1)` → `Chest(w1)`. Its own docstring
says it is for short category labels and never for prose.

**Statue effects lost their capital to their marker.** `capwords` capitalises the
first *character*, so `@base_damage` came out `@base Damage` on all 32 statues.
**Fixing `TitleText` globally was measured and rejected**: it would turn
`4th Anniversary` into `4Th Anniversary` in **324** other exported strings.

**A subclass of a positional model inherits no columns.**
`__pydantic_init_subclass__` pops each `column()` marker off the shared
`FieldInfo`, **so the parent consumes them and the subclass gets `columns == {}`.**
Nothing relies on it, so it is recorded rather than fixed.

**Two tools were reading the wrong save, and it was the sort of wrong that looks
right.** `sorted(saves.glob("*.json"))[-1]` puts `latest.json` **first**, so "the
newest save" was the second-oldest — **still a real save, with real numbers, seven
months stale.** Both now sort on the save's own clock.

**`jinja2` was declared in `requirements.txt` but imported nowhere** before the
app. The "no new dependency" reasoning assumed an existing usage to match voice
against; **there was not one.**

---

## Measurements that changed what was built

**The item definitions hold 2,441 items in three block shapes**, and no item
carries both `equip` and `consumable`. **53 distinct `typeGen`s; 3.0's chain
dispatched 44** — the 9 it missed are exactly the gap between 2,441 and 3.0's
2,400 published rows.

**The `consumable` block is really two shapes.** Only the 222 items registered
through `Consumable` carry `Effect`/`Trigger`/`Amount`/`Cooldown`; the other 1,003
are quest items. **Chosen by the keys present rather than by `registeredBy`,
because `bCraft` items are registered both ways.**

**`MonsterRepo` has an entry named `Copper`** — a mining node — as well as the
item. **Card naming has to ask the item table first, and 3.0 got this right.**

**`PlayerCapacities` has three groups, not two.** 3.0 read the first two by index
and never said why.

**All 110 obols carry `lvReqToCraft` 1 and `lvReqToEquip` 1.** 3.0 published 0, so
**two of those three zeroes were invented.**

---

## What the saves and the harness measured

**The build a save belongs to is stated by both of them, and nobody had looked.**
`_event_PLAY` refuses to start unless the server agrees and **names the numbers it
will accept**; the save keeps the server's whole variable table. Across all 49
archived builds the accepted numbers **rise strictly with the hand-assigned
labels** — an independent check on 49 labels that could not otherwise be verified
at all.

**A save dates itself and two of the four filenames are wrong** — one was taken a
week after its name. **No code reads a filename for anything.**

**Which build's key table is used barely matters, and that was measured rather
than assumed.** The oldest save read with 1.00's table and with 1.20b's places the
**same 711 keys identically.**

**11 of the newest save's 797 keys appear nowhere in the bundle.** They are
written by the **server** — the file-level form of the same fact that makes 848
slots unnameable from code.

**`reports/unknown-indexes.md` was 12 rows stale.** Regenerating gives 46 at 1.19
*and* at 1.20b, **so the extra twelve are not a change in the game.**

**Every disagreement the statement checker reported was its own defect**, found,
fixed, and each now a test. The five that mattered:

- **`return a, b, c` runs `a` and `b`.** Converting it as an expression drops every
  assignment before the last comma — **61 of 148 runnable rules "disagreed"** over
  a cache the page had filled in.
- **`s = (x = 0)` is worth 0, not a re-read of `x`.** Returning the target made two
  names alias, so a loop counter and the total it accumulated shared one slot.
- `e = getGameAttribute("DNSM"), e.h.X = 5` **needs the local to name the
  container; `e.h.X = t` is a copy and must not.**
- `Math.pow(-8, 0.37)` is NaN and `Math.floor(Infinity)` is Infinity. **Python
  returns a complex and raises; following Python made 20 real rules unrunnable**,
  and the comparison is against the game rather than against Python.

**94 answers ran only by inventing a read, and are counted rather than reported.**
**An answer resting on a number this checker made up is not a check.**

**The 129 unmatched values are not functions we name differently**, which the
brief said to establish before assuming. They are `_customBlock_` functions taking
their arguments straight, with no string key to dispatch on. **The bundle defines
236 and our corpus covers 57** — a larger ceiling than any rule count.

### The harness

**`N.js` loads outside a browser** — 24 MB, evaluated by Node in **under 300 ms**
with permissive DOM stubs, no error.

**237 rule functions, on seven objects**, under names the compiler reassigns every
build, so they are **discovered rather than written down.**

**The debug handle the brief rested on occurs zero times in the shipped bundle.**
Confirmed live before it was measured: the game was launched with
`--remote-debugging-port`, CDP answered, and the handle was undefined.

Four defects, **each of which looked like the game disagreeing with us**:

- **One engine holder was set instead of all seven.** Each module has its own alias
  for the same class; **308 of 353 calls threw.**
- **Attributes the save holds in pieces were dropped.** `Cards` is four keys;
  taking only the fragment that *is* the whole attribute left them invented.
- **Three recorded files each hold a `global_bonus_1`.** Keyed by the bare name,
  one file's answer was matched to another file's call.
- **34 large numbers were recorded wrapped** as `{"type": "large_number", …}` — the
  recording tool's packaging, not the game's answer, **and every one read as a
  difference.**

**Warming the caches with the game's own rules is worth 8 agreements.** Nothing
writes a cache but the game.

**What the harness cannot reach**: `DNSM.CompanionBon` is written inside a scene
`init` handler, so `Companions` answers 0 — **which is what the game answers on a
cold cache, and is a real answer to a different question.** The bonuses that
multiply by it come out **exactly three times small, which is how the cause was
found.**

**A red herring, recorded so nobody chases it twice.** The game exited twice
during the live experiments, once with the debugger attached and once without.
Windows logged no Application Error either time — only its memory-*growth*
diagnostic, on a machine with 36 GB free. **Neither exit was the debugging port.**

### Task A39, and the two defects only it could find

**Every check before it put two of *our* readings of the bundle against each
other, so a mistake shared by both was invisible to all of them.**

- **`asNumber` belongs in the arithmetic, not in the read.** Coercing at the point
  of reading **looked equivalent.** It turned `"1"` into `1.0` *before* a
  comparison, so `Holes.BuildCost` returned **50 where the game returned 6**.
- **`==` is JavaScript's, not Python's.** `"1" == 1` is true in the compiled game.
  Fixing the first defect surfaced 67 differences that were all `10` against `"10"`.

**Two artefacts of the comparison itself, found and removed.** Warming the
harness's caches while our evaluator answers a cache read with 0 made a rule differ
**with nothing wrong on either side**, so both sides run cold. And within one batch
an earlier call filled a cache a later one read warm, **so the same rule answered
differently depending on what had been asked before it.**

**Deciding a convention too early cost 21 rules, and it was only visible because
the count went down.** The obvious reading of the `hasOwnProperty` split took 972
rules to 951. **A count that falls is the cheapest possible way to learn that**,
and it is an argument for measuring each convention on its own rather than in a
batch.

**The dumb class scan misfires exactly once, and says so.** That is the shape a
second implementation is **supposed** to fail in.

---

## Design calls worth not re-litigating

**`render()` signatures were left exactly as they stood.** The `--limit`,
`--context`, `--full` flags are genuine per-invocation choices; **moving them into
constructors would only relocate the same parameter while coupling *what changed*
to *how much to print*.**

**`store/report.py`'s `Changelog` was not rewritten around the new protocol.** It
does more than loop: it handles a `MissingArtefact` per comparison, **which must
render as "not comparable", never as "no changes"**. Rewriting it would be a
second, riskier change bundled into a moves-not-rewrites task.

**`logic/rules.py` went to `logic/`, not `diff/` or `store/`.** Measured by grep:
`store/` only wants a path constant and the comparison; it is `logic/markdown.py`
that calls the writers. **Leaving them in `diff/` would make `logic/` reach into
the comparison package for its own artefact** — backwards from every other
dependency in the tree.

---

## Task A40, 2026-08-29

**The bundle states its own version, in every capture there is.** `RANDOlist`
carries the release banner and the banner names the version. Re-measured across
the whole archive before anything was automated on it:

```
49 captures: 21 exact, 28 agree via hotfix suffix, 0 state nothing, 0 ambiguous
```

No bundle has two rows matching the pattern, so the single answer is never a coin
toss. **The CLI's standing claim -- that the game reads its version from the
server and so a name must be supplied -- was therefore false**, and it was
repeated in nine places including `standards/architecture_patterns.md`. All
corrected. What the bundle never states is the **hotfix letter**: `1.20b`'s
bundle says `1.20` exactly as `1.20`'s does.

**The app's browsers had been opening on the oldest build in the archive.**
`views._default_version` read `reversed(archive.entries())`, which is capture
order -- and since Task A32 re-captured 48 builds in one afternoon, capture order
runs newest-first, so `reversed()` yielded `1.00`. Both browsers defaulted to
1.00 while the picker beside them listed 1.20b at the top. `in_build_order`
existed for exactly this and the changelog already used it; the app was missed.
**Found by opening the page, not by reading it.**

**The brief's second app awkwardness was wrong.** It said 22 commands rendered as
a flat list ignoring their tiers. Measured in a browser: the page already carried
four purpose headings and already showed each tier. The real weakness was that
all three tiers were the same grey pill.

**`tools/` clusters by imports, and two filename readings were wrong.**
`where_used` reads like a report for a human and is nothing but a dependency of
`port_coverage`; `shipped_names` is the same shape under `reports.questions`.

**The four `against_bare*` modules are four different checks**, not four
generations of one tool -- names, constants, operators, evaluated values, each
docstring naming what the one before it cannot see. Not consolidated.

**One reference was already dead before this task**, and is left alone because it
lives in the historical record: `.claude/tasks/done/A38-our-own-oracle.md` names
`idleonwikibot.tools.live_oracle`, a module that exists nowhere in the tree.

**A JavaScript syntax error that only a browser could find.** The command page's
line classifier had its newline escapes mangled, so the whole script failed to parse
and the form silently fell back to a GET. `pytest`, `ruff` and `mypy` were all
green over it. Nothing in this project tests a template's JavaScript.

---

## The game disagrees with itself about where five NPCs are (2026-09-01)

**All five are the developer's own inconsistency and none is ours.** Found by
joining `NpcRepo`'s declared location to the maps the game's own data places the
NPC in. Printed in full by `reports/npc-placement.md`; here so nobody spends an
afternoon "fixing" one.

| NPC | Declared | The map it stands in |
| --- | --- | --- |
| Lord of the Hunt | `Trappers Folly` | `Trappers Folley` |
| Telescope | `Where The Branches End` | `Where the Branches End` |
| Secretkeeper | `Tutorial` | `TutorialA` |
| Meel | `Secret` | `Meel's Crypt` |
| Obol Altar | `Encroaching Forest Villas, YumYum Grotto` | `YumYum Grotto` |

Two are spelling and case, one names a place loosely, one records a *kind* of
place. The fifth is a field failing in the open: `Obol Altar` holds two
locations comma-joined into one string, because a single string cannot hold what
is true. **Nothing in the data says which spelling was meant**, so this project
prints both and corrects neither -- pattern 4 applies with unusual force here,
because either correction looks obviously right.

**The brief called the declared field the game's word. It is the wiki's.** It
lives in `overrides/tables/npc_heads.toml`, the surviving part of a scrape whose
repository decision 3 dropped, and nothing can regenerate it. Pattern 3.

**`MapSceneRepo.mainNpc` is not a census of NPCs**, though it reads like one.
270 of its 327 rows carry a value; **159 are the game's padding `Z`**, and of the
99 distinct values **20 are monster ids or `Nothing`** -- `steak`, `snailZ`,
`w5a1`. It is the map's headline subject, and it places nothing. It does name 17
NPCs no map file places, and it contradicts the map files for two more.

**`MapSceneRepo` publishes `mainNpc: "Z"` for those 159 padded slots.** Its
`_one` reads the game's `_` as blank and lets `Z` through, while `MapNameRepo`
recognises `Z` as padding and drops the row. Not touched here -- it is another
task's file and the rows are honestly padding either way -- but a reader joining
the two will meet it.
