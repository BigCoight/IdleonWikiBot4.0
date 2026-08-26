# What works today

Measured, not estimated. Re-measure before trusting it.

## Working

- Extraction is fully AST-based and handles the minified Steam bundle and the
  prettified historical codefiles identically. 308 sections from 685 candidates --
  308 rather than 307 since `_scenes` joined `_assets` and `_resources`.
- 78 repositories build. 20 problems -- 15 genuine duplicate names in the game's
  own data and 5 counting the 41 items whose `typeGen` no model claims
  (decision 79). Zero validation failures. 29,944 rows, 29,304 keyed.
- Verified against a 3.0 export at 2.28: 13/32 byte-identical, every difference
  explained — intended renames, 3.0 silently dropping substitution slots, a real
  3.0 bug in `SaltLickRepo`, and `-1` vs `null` from 3.0's `Integer` coercion.
- 997 logic rules rewritten with nothing unhandled, published as markdown pages.
  Task 06 simplified them: 264 still carry engine residue (down from 271
  multi-statement), flagged in place and in `_residue.json`. See below.
- 17,936 assets catalogued, **4,898 named (27.3%)** -- 318 of them by the scene
  table, read for the first time on 2026-08-25.
- Four diffs: `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`.
- **872 tests**, `ruff` and `mypy --strict` clean over **336 files**, confirmed
  2026-08-26 with Task 08 landed. 298 of those tests are one parametrised case
  per module, checking every module in the package imports -- `mypy` does not
  execute anything and so cannot see a circular import.
- The version archive holds six captures. **1.20's `N.js` and `default.pak` are
  archived**, so it is the first build that can be re-derived; the other five
  never can be. Every capture from here archives its inputs with no flag.
  `archive/blobs/` is frozen -- it is still the only copy of 76 of 1.19's
  pictures -- and `cache/blobs/` holds 16,646 unpacked ones that actually open.
- `python -m idleonwikibot images --version 1.20` writes **17,440 PNGs in 26 seconds**
  under readable names. `python -m idleonwikibot release` assigns version numbers from
  `.claude/changes/`. Task 16, done 2026-08-26.
- `python -m idleonwikibot app` serves the changelog, a rule browser and a data browser
  over the archive, stdlib `http.server` + `jinja2`. Task 07, done 2026-08-26 --
  see `state/findings.md` for what it measured.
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
- 325 asset families unidentified, ranked with evidence in `docs/asset-families.md`.
  **53 of those are ones the bundle builds by name**; the other 272 have nothing
  but a size behind them. Reviewed twenty at a time — see Task 10.
- 24 ragged-section indices unidentified, in `docs/unknown-indexes.md`.
- Three suspected fork off-by-ones awaiting the maintainer's wiki knowledge:
  `Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]`. The maintainer deferred these on
  2026-08-25 — "leave them for now" — so the bindings stand and the item is open
  on purpose.

Two items left this list on 2026-08-25 and are not coming back:

- **`scenes.mbs` reads.** `extract/scenes.py`, `_scenes.json`, and a fourth
  `AssetRepo` naming route. 318 files named. See below.
- **Save-state slots are a dead end**, recorded as a settled limit in
  `docs/architecture.md` rather than as work that might one day close.

