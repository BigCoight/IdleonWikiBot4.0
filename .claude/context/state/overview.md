# What works today

**Measured, not estimated. Re-measure before trusting it.** Numbers move under
you; this file keeps the newest measurement of each thing, not the series.

**Last full re-measure: 2026-08-30 at 4.43.1, on 1.20c's patch day (Task A43).**

| | |
| --- | ---: |
| Repositories | **150** |
| Rows | **41,354** |
| Tests | **2,165**, all passing |
| `ruff` / `mypy --strict` | clean over **624** source files |
| Captures | **50**, 1.00 to 1.20c, every one with bundle and pak |

**Rows are counted off `archive/<hash>/data.json`**, which is what reproduced the
41,260 this replaces. Summing `generated/exported/<label>/list/*.json` instead
gives 42,071 and 42,165 for the same two builds -- the same +94 delta off a
different base, because the export directory holds files the capture does not.
**Say which denominator a row count came from**; two are in use and they differ
by about 800.

---

## The pipeline

**Extraction is fully AST-based** and handles the minified Steam bundle and the
prettified historical codefiles identically. **314 sections from 710
candidates** on the current install.

Five joined passes write alongside the ordinary sections: `_assets`,
`_resources`, `_scenes`, `_savekeys` (**175 entries across 174 keys** — what the
cloud save calls each engine attribute).

**Repositories build with zero validation failures.** Problems are genuine
duplicate names in the game's own data plus the items whose `typeGen` no model
claims (decision 79).

**Four diffs:** `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`.

**One package, `idleonwikibot/`, and the command is `python -m idleonwikibot`** —
no install step, because `-m` puts the working directory on `sys.path`.
`generated/` holds the regenerable trees; `archive/` stays a sibling of it. Root
is 12 entries, from 26.

**Since Task A40 the package top level is the three folders a person adds to** —
`models/`, `repos/`, `overrides/` — plus `reports/` for what the tools write and
`core/` for all the machinery (decision 169). `docs/` is the manual and nothing
else. `python -m idleonwikibot commands` prints every command and what it needs;
`commands --write` regenerates `docs/commands.md` off the parser itself.

---

## Names, images and sprites

**Shipped display names** reach 15 repositories (decision 109). Rows the game
names nothing are listed in `reports/shipped-names.md` rather than hidden.

**Assets are catalogued and named through six routes** — item, family binding,
the Stencyl resource table, the scene table, the sprite sheet's own animation
name, and monster. A display name that is the id spelled back, or the game's own
`DONTFILL`, does not count (decision 129), which is what let the card families
reach `CardRepo`.

**`images --version <v>` writes PNGs under readable names**, and the repository
decides the folder (decisions 123–128). **8 top-level entries, from 309** —
`Item/Helmet/`, `Cards/Blunder Hills/`, `Enemies/`, and `_other/` for the **74%
no repository accounts for**. Measured on 1.20c: **17,517 catalogued, 14,988
written**, 1,266 disambiguated, 878 directories, and **11,106 to `_other/`** --
which is the 74%, *of what is written*. Against the catalogued total it is 63%,
so the denominator has to be said. Second copies (`_x1` and the `Cards*` 1x spellings)
are catalogued and not exported. `images/_index.json` says where every catalogued
image went or why it did not, and the export **refuses to finish unless those
reconcile by file** (decision 127).

**`sprites --version <v> --report` cuts the monster sheets into GIFs** — idle,
walking, dying — beside the sheets themselves. Which sheet belongs to which
monster comes out of `resources.mbs`; **the frame grid is the one thing the game
does not ship**, so it is detected and audited against the envelope of twenty
known-good cuts. `reports/sprite-grids.md` ranks them and
`overrides/sprites/sprite_grids.toml` always wins. **Pillow is the only dependency this
took** (decision 134).

---

## The app

**`python -m idleonwikibot app`** serves four views over the archive, on stdlib
`http.server` + `jinja2`: the changelog, a rule browser, a data browser, and a
command runner.

The parser carries **24 runnable leaves and 141 arguments**, and every field is
walked off `cli.build_parser()`, so a command added to `cli/` appears with no
other change. **21 of the 24 are offered**; `archive forget`, `release` and `app`
are withheld with their reasons on the page (decision 152).

**One word per concept** (decision 172): `--version` is always which build and is
always resolved through the archive, a pair of builds is always two positionals,
and an explicit input file is always `--bundle` or `--pak`. On the read side
`--version` is optional and means the newest capture, and the command says which
it chose. **Nothing is named by hand** — `update` reads the build's own stated
version out of `RANDOlist` and letters a hotfix itself (decision 174).

Captures render as **21 releases rather than 50 flat rows**, `export`, `images`
and `sprites` show progress bars backed by real counts, and nothing else does
(decision 180).

Runs are real subprocesses over chunked transfer encoding, **one at a time**,
with the capture's label typed back before anything touches `archive/`, and every
run appended to `generated/runs.jsonl`.

---

## The logic corpus, and what checks it

**1,069 rules rewritten** on 1.20c (1,070 on 1.20b) with nothing unhandled, published as markdown pages.
Rules still carrying engine residue are flagged in place and in `_residue.json`.

Four independent checks, in increasing strength:

| Check | Result |
| --- | --- |
| page against bundle (`against_bare_values`) | **865 of 1,070 rules, 0 disagreements** |
| our rules against the game's recorded answers (`oracle`) | 87 agree, 2 disagree — both resting on save state recorded 16 hours before the save |
| absurdity sweep over a real save | 1,661 answers judged, 2 flagged |
| **our rules against the game's own functions** (`rules_against_the_game`) | **1,527 agree, 14 differ across 5 rules**, 337 rules compared |

The last is the first real test the corpus has had. It found two evaluator
defects: `asNumber` belonged in the arithmetic and not in the read, and `==` is
JavaScript's rather than Python's.

**The game's own functions run without the game** (Task A38). `harness/` evaluates
`N.js` in Node with a stub DOM, splices one `eval` accessor into the module
scope, and answers `getGameAttribute` from a real save and the extracted
sections. **237 rule functions reachable**, against the 57 the corpus covers;
`harness/loaded.py` starts the game on a save with its own loader, and
`harness_oracle` then reproduces **335 of 353** live-client answers. **Node is needed for this and nothing else.**

---

## The archive

**50 captures**, 1.00 to 1.20c, **every one with its `N.js` and its
`default.pak`.** Tracked in git (decision 140), paks in LFS.

**1.20c is the first capture stamped `formatVersion 5`**; the other 49 are all
`3`. So it is also the first pair a comparison has crossed a real format
boundary on -- see `state/archive.md` for what that reading cost and what it did
not.

The archive was destroyed on 2026-08-28 — a junction into it was followed by
`git worktree remove --force`, taking seven captures, both bundles, both paks and
16,646 blobs. **Task A32 then recovered more than was lost** by asking Steam for
old manifests, which disproved decision 85's premise that a lost bundle cannot be
re-fetched. **1.19, which could never have come back any other way, is among
them** — though its *pre-loss* derived artefacts are still frozen as old-code
output (see `archive/1.19/PROVENANCE.md`).

`archive/blobs/` is frozen; `cache/blobs/` holds unpacked images that open.

**`generated/exported/latest/` is committed** and `update` refreshes it, so
`git diff` on it is what a patch changed.

---

## A fifth input

**Four real cloud saves and 431 of the game's own recorded answers**, committed
under `outside_data/` (Task A35). A save is read through the game's own key table
— **775 of the newest one's 797 keys placed** — and tied to a build by the
`GameVERSION` that build refuses to start against, which **across all 49 archived
builds rises strictly with the hand-assigned labels.** That is an independent
check on 49 labels nothing else could verify.

---

## Open loops — none of these finish

**Porting: 130 of 159 (82%).** Tracked in `reports/still-to-port.md`; regenerate
with `core.tools.port.port_coverage --source <fork>`. Blocked rows are counted by *why*.

**Asset families: 36 of 304 identified**, ranked with evidence in
`reports/asset-families.md`. Some are excluded because another naming route already
covers every file (decision 122). `reports/unnamed-images.md` goes at it from the
other end, with a measured verdict per group; **3,409 pictures have no family to
count through at all, and that is the ceiling no binding moves.**

**Ragged-section indices**, in `reports/unknown-indexes.md`.

**Save slots: proposed, none confirmed**, in `reports/save-slots.md`. The atlas
holds 145 names across **5 of 28 keys** — the transcription stopped early, and
~53 names across 23 keys are still reachable. Four real saves **refute 148**
proposals and **name none**. **1,420 slots are written somewhere in the bundle
and 848 are read and never written, which is the ceiling nothing moves.**
Only a `confirmed` entry is printed in the logic, so no formula has changed yet.

**The statement language.** The value check runs 865 of 1,070; the remaining 205
are Task A37, grouped by cause.

**Three suspected fork off-by-ones** — `Spelunky[34]`, `Spelunky[37]`,
`HolesInfo[52]` — deferred by the maintainer on 2026-08-25: *"leave them for
now."* The bindings stand and the item is open **on purpose**.

**The bigger ceiling than any of these:** the bundle defines **236
`_customBlock_` functions and the corpus covers 57.** The harness is the only
route to the rest.
