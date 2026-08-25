# What works today

Measured, not estimated. Re-measure before trusting it.

## Working

- Extraction is fully AST-based and handles the minified Steam bundle and the
  prettified historical codefiles identically. 308 sections from 685 candidates --
  308 rather than 307 since `_scenes` joined `_assets` and `_resources`.
- 61 repositories build. 12 problems, all genuine duplicate names in the game's
  own data. Zero validation failures.
- Verified against a 3.0 export at 2.28: 13/32 byte-identical, every difference
  explained — intended renames, 3.0 silently dropping substitution slots, a real
  3.0 bug in `SaltLickRepo`, and `-1` vs `null` from 3.0's `Integer` coercion.
- 997 logic rules rewritten with nothing unhandled, published as markdown pages.
  Task 06 simplified them: 264 still carry engine residue (down from 271
  multi-statement), flagged in place and in `_residue.json`. See below.
- 17,936 assets catalogued, **4,898 named (27.3%)** -- 318 of them by the scene
  table, read for the first time on 2026-08-25.
- Four diffs: `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`.
- 418 tests, `ruff` and `mypy --strict` clean over 241 files, confirmed
  2026-08-25 with Task 09's triage landed. The 241 includes `tools/` for the
  first time (decision 55); it was 232 without it.
- The version archive holds five captures and 16,232 image blobs.
- `python -m cli app` serves the changelog, a rule browser and a data browser
  over the archive, stdlib `http.server` + `jinja2`. Task 07, done 2026-08-26 --
  see `state/findings.md` for what it measured.

## Outstanding work not in this job

- **102 repositories still to port from 3.0**, not 39. Coverage is 58 of 160 --
  36%. Measured 2026-08-25 against the fork, which is the source (decision 53):
  34 blocked behind other repositories, 28 indexed into a ragged section, 17 whose
  section is not a flat table, 11 reading two sections, 6 whose mapping or types
  the generator cannot prove, 3 hand-authored constants, 2 whose section is not
  available, 1 custom key. Tracked in `docs/still-to-port.md`; regenerate with
  `python -m tools.port_coverage --source <fork> --version 1.19`.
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

