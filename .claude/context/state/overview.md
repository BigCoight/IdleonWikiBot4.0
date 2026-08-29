# What works today

Measured, not estimated. Re-measure before trusting it.

## Working

- Extraction is fully AST-based and handles the minified Steam bundle and the
  prettified historical codefiles identically. 308 sections from 685 candidates --
  308 rather than 307 since `_scenes` joined `_assets` and `_resources`.
  A fifth pass joined them on 2026-08-27: `_savekeys`, **175 entries across 174
  keys**, which is what the cloud save calls each engine attribute. On the
  current install that reads **314 sections from 710 candidates**.
- 78 repositories build. Re-measured 2026-08-26 on 1.20a: **30,389 rows, 29,751
  keyed, 20 problems** -- 15 genuine duplicate names in the game's own data and
  5 counting the items whose `typeGen` no model claims (decision 79). Zero
  validation failures. The 29,944/29,304/19 recorded here before was taken
  before the enemy group landed and is not the comparator.
- **2,455 of 2,715 rows across 15 repositories now carry the display name the
  game itself ships** (decision 109). The 260 that do not are listed in
  `docs/shipped-names.md` rather than hidden. Task 10, 2026-08-26.
- Verified against a 3.0 export at 2.28: 13/32 byte-identical, every difference
  explained — intended renames, 3.0 silently dropping substitution slots, a real
  3.0 bug in `SaltLickRepo`, and `-1` vs `null` from 3.0's `Integer` coercion.
- 997 logic rules rewritten with nothing unhandled, published as markdown pages.
  Task 06 simplified them: 264 still carry engine residue (down from 271
  multi-statement), flagged in place and in `_residue.json`. See below.
- On 1.20a: **18,311 assets catalogued, 5,252 named (28.7%)** -- 2,119 by item,
  1,432 by family binding, 1,083 by the Stencyl resource table, 320 by the scene
  table, **221 by the sprite sheet's own animation name** (decision 135), 77 by
  monster. That last route matches the kth animation to the kth sheet, and a
  record the scan could not read used to be skipped rather than stopped on,
  which put 58 monsters' names on other monsters' sheets (decision 139). It now
  names 161 by position and the other 60 from
  `overrides/sprite_sheets.toml`, where the pairings worked out by hand live
  (decision 140). A display name that is the id spelled back, or the
  game's own `DONTFILL`, no longer counts as a name (decision 129), which is
  what let the card families reach `CardRepo`: `CardsA0.png` is the Green
  Mushroom card. (1.19 was 17,936 and 4,898.)
- Four diffs: `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`.
- **1,176 tests**, `ruff` and `mypy --strict` clean over **388 files**,
  confirmed 2026-08-26 with Task 18 landed. 298 of those tests are one parametrised case
  per module, checking every module in the package imports -- `mypy` does not
  execute anything and so cannot see a circular import.
- **1,604 tests, 28.9-29.3s full suite, ~18.5s with `-m "not slow"`.** Task 25,
  2026-08-27: five tests across three files each parsed the installed game's
  24 MB bundle independently -- 43.2s of a 63.4s suite. One session-scoped
  fixture (`tests/conftest.py:real_decipherer`) makes that one parse; the five
  are marked `@pytest.mark.slow`, registered in `pytest.ini`.
- The version archive holds six captures. **1.20's `N.js` and `default.pak` are
  archived**, so it is the first build that can be re-derived; the other five
  never can be. Every capture from here archives its inputs with no flag.
  `archive/blobs/` is frozen -- it is still the only copy of 76 of 1.19's
  pictures -- and `cache/blobs/` holds 16,646 unpacked ones that actually open.
- `python -m idleonwikibot images --version 1.20a` writes **14,914 PNGs** under
  readable names, and the repository decides the folder (decisions 123-128).
  **8 top-level entries, from 309**: `Item/Helmet/`, `Cards/Blunder Hills/`,
  `Enemies/`, and `_other/` for the 11,256 -- 75% -- no repository accounts for,
  which keep their clustered family folders. 2,526 second copies are catalogued
  and not exported: 2,244 `_x1` plus the 282 `Cards*`, which are the 1x cards
  under a different spelling. `images/_index.json` says where every one of the
  17,440 catalogued images went or why it did not, and the export refuses to
  finish unless those reconcile **by file** (decision 127). Task 18,
  2026-08-26. `python -m idleonwikibot release` assigns version numbers from
  `.claude/changes/`. Task 16, done 2026-08-26.
- `python -m idleonwikibot sprites --version 1.20a --report` cuts the monster
  sprite sheets into **284 GIFs** -- idle, walking, dying -- into
  `images/Enemies/Sprites/<world>/` beside the sheets themselves. Which sheet
  belongs to which monster comes out of `resources.mbs`; the frame grid is the
  one thing the game does not ship, so it is detected and audited against the
  envelope of twenty cuts known to be right: **101 of 198 clean and written as
  284 GIFs, 97 withheld, 21 sheets with no possible grid cut into nothing**. `docs/sprite-grids.md`
  ranks them and `overrides/sprite_grids.toml` always wins. Pillow is the only
  dependency this took (decision 134). Task 18 phase 4, 2026-08-26.
- `python -m idleonwikibot app` serves the changelog, a rule browser and a data browser
  over the archive, stdlib `http.server` + `jinja2`. Task 07, done 2026-08-26 --
  see `state/findings.md` for what it measured.
- **The app runs commands too** (Task 20, 2026-08-26). A fourth view: a grouped
  list, a generated form per command, and a run view that streams. The parser
  carries **17 top-level commands, 20 runnable leaves and 102 arguments** -- not
  the 87 the brief estimated -- and every field is walked off
  `cli.build_parser()`, so a command added to `cli/` appears with no other
  change. **17 of the 20 are offered**; `archive forget`, `release` and `app` are
  withheld with their reasons on the page (decision 152). Runs are real
  subprocesses over chunked transfer encoding, one at a time, with the capture's
  label typed back before anything touches `archive/`, and every run appended to
  `generated/runs.jsonl`. Verified end to end in a browser: `changelog 1.19 1.20`
  streamed 1,054 lines and reported `[exit 0, 1.8s]`.
- **The whole codebase is one package, `idleonwikibot/`, and the command is
  `python -m idleonwikibot`** -- no install step, because `-m` puts the working
  directory on `sys.path`. `generated/` holds the three regenerable trees;
  `archive/` stays a sibling of it. The root is 13 entries, from 26. Task 08,
  done 2026-08-26; the structural numbers are in `state/structural.md`.

## Outstanding work not in this job

- **85 repositories still to port from 3.0.** Coverage is 75 of 160 -- 47%,
  re-measured 2026-08-26 against the fork, which is the source (decision 53),
  after the enemy group landed: 27 indexed into a ragged section, 23 blocked
  behind other repositories, 14 whose section is not a flat table, 9 reading two
  sections, 6 whose mapping or types the generator cannot prove, 3 hand-authored
  constants, 2 whose section is not available, 1 custom key. Tracked in
  `docs/still-to-port.md`; regenerate with
  `python -m idleonwikibot.tools.port_coverage --source <fork> --version 1.19`.
  **`ItemRepo` is 14 repositories away, from 19** -- measured through its whole
  38-repository closure. The NPC group is now what stands in the way.
- **268** asset families unidentified on 1.20a, ranked with evidence in
  `docs/asset-families.md`. 353 gathered, 36 confirmed by hand, and **71 excluded
  because another naming route already covers every file** -- decision 122, which
  freed ten of the round's twenty slots. Reviewed twenty at a time — see Task 10.
  `docs/unnamed-images.md` (Task 18) goes at it from the other end: 10,933
  pictures with no name, and a measured verdict per group saying what each would
  need. **3,409 of them have no family to count through at all**, and that is
  the ceiling no binding moves.
- 24 ragged-section indices unidentified, in `docs/unknown-indexes.md`.
- Three suspected fork off-by-ones awaiting the maintainer's wiki knowledge:
  `Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]`. The maintainer deferred these on
  2026-08-25 — "leave them for now" — so the bindings stand and the item is open
  on purpose.
- **A fifth input: four real cloud saves and 431 of the game's own answers**,
  committed under `outside_data/` (Task 35). A save is read through the game's
  own key table -- 775 of the newest one's 797 keys placed -- and tied to a build
  by the `GameVERSION` that build refuses to start against, which across all 49
  archived builds rises strictly with the hand-assigned labels.
- **The value check runs 865 of 1,070 rules and every one agrees**, from 668.
  The 202 that ran statements now run: `tools/statements.py` interprets
  assignment, `if`/`elif`/`else`, a counted loop, `break` and `return` on both
  sides. What is left is 205 rules and Task 37.
  `python -m idleonwikibot.tools.oracle` goes further and checks our rules
  against the game's own recorded answers -- **87 agree, 2 disagree**, and both
  disagreements rest on save state recorded 16 hours before the save was taken.
  `tools/absurdity.py` judges 1,661 answers over the real save and flags 2.
  **The bundle defines 236 `_customBlock_` functions and the corpus covers 57**,
  which is a bigger ceiling than the 205; Task 38 is the only route to it.
- **The game's own functions run without the game** (Task 38). `harness/`
  evaluates `N.js` in Node with stub DOM, splices one `eval` accessor into the
  module scope, and answers `getGameAttribute` from a real save and the
  extracted sections. **237 rule functions reachable**, against the 57 the
  corpus covers; `python -m idleonwikibot.tools.harness_oracle` reproduces
  **130 of 353** answers recorded from a live client exactly, and counts the
  rest rather than hiding them. Node is needed for this and for nothing else.
- **813 save slots proposed and none confirmed**, in `docs/save-slots.md`.
  Four real saves **refute 148** of them -- 138 the writes call flags that hold
  something else, 10 they call counters that hold text -- and name none. 742 of
  the 848 read-never-written slots now have a real value beside them.
  Task 24 reopened the dead end below; Task 27 made a slot a **path**, so
  `save.Holes[11][37]` is expressible and the write finder can see it. **1,420
  slots are written somewhere in the bundle**, from 949 -- 471 of the new ones
  two or more brackets deep -- and 848 are read and never written, which is the
  ceiling nothing moves. Task 24's 949/648 was a depth-1 measurement and the
  report says so. 143 names are transcribed by hand from `idleon-efficiency`;
  `Holes[11]` was removed from that set, because it is read as nine different
  things and no name belongs on the row. Confirm into
  `overrides/save_indexes.toml`; only a `confirmed` entry is printed in the
  logic, so no formula has changed yet.

One item left this list on 2026-08-25 and is not coming back:

- **`scenes.mbs` reads.** `extract/scenes.py`, `_scenes.json`, and a fourth
  `AssetRepo` naming route. 318 files named. See below.

And one came back:

- **Save-state slots were a dead end** and were reopened on 2026-08-27, on two
  stated grounds: the developer has no documentation to ask for, and the route
  the closure named had never been measured. See `docs/architecture.md`, which
  keeps the closure and the reopening in one place.


## Task 19, measured 2026-08-26

- **80 placeholder field names across 23 repositories**, unchanged from the
  brief's probe, and they collapse to **74 distinct columns of 21 sections**
  because `Owlz` is read three times over the same three columns. All 74 are in
  `docs/questions-for-the-developer.md` with sample values;
  `docs/questions-internal.md` carries the repository and field behind each.
  Six more sit on models no repository declares (`StampData` 4,
  `PostOfficeUpgrade` 2) and are counted rather than asked about.
- **A patch is now a page per repository and per logic function.** 1.19 -> 1.20
  writes an index plus **33 pages** -- 15 data, 18 logic -- under
  `generated/exported/1.20/changelog/`, and the app serves the same at
  `/changelog/<kind>/<slug>`.
- **`AssetRepo` reported 18,311 rows changed with nothing under them** comparing
  1.20 against 1.20a. The asset model gained `frames` in Task 18 and an absent
  field compared equal to a `None` one. Now stated: *"18311 changed (17405 of
  them only in fields these two captures did not both have)"*.
- **Both captures say `format 0`, so `format_warning()` never fires on that
  pair** even though one holds 68 repositories and the other 78. The format
  version was not bumped when the enemy group and `frames` landed. Not this
  task's to fix -- decision 96's mechanism is right and the number is stale.
- Export unchanged: **78 repositories, 30,389 rows, 29,751 keyed, 20 problems**
  on 1.20a, and `repo/` is byte-identical to the same capture exported with the
  pre-task code.

## The archive after the loss, measured 2026-08-28

`archive/` holds **one capture, `1.20a`**, where it held seven. `generated/` was
emptied at the same time and has been rebuilt; `cache/` is gone. Six captures,
and the only copies of 1.19's 76 pictures, are unaccounted for.

**Decision 85 -- a lost bundle cannot be re-fetched -- is not settled after
all.** Steam serves a depot by manifest id to an account that owns the game, and
**Steam's own cache on this machine holds two manifests for depot 1476971**: the
installed build, and `1658369253347520411` from 2026-08-25 17:10 UTC, six hours
earlier, 371 bytes and one chunk different. That is a build this machine no
longer has, and its id is what a download is asked for by. Whether Steam still
serves it is untested: the fetch needs the client's console and is the
maintainer's to run.

The brief for that work said the local depot cache was empty. The *library's*
`steamapps/depotcache` is; Steam's own, beside the client, held **667
manifests**.
