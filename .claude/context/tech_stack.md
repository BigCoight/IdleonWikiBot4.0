# Tech stack

## Runtime

- **Python 3.13**, venv at `.venv/`. On Windows the interpreter is
  `.venv/Scripts/python.exe`.
- Not a package. A codebase run with `PYTHONPATH=. python cli.py <command>`.
  Deliberate — see `decisions_log.md`.

## Dependencies

| Package | Version | Why |
| --- | --- | --- |
| `tree-sitter` | 0.26.0 | Parses the 24 MB minified bundle |
| `tree-sitter-javascript` | 0.25.0 | The grammar |
| `pydantic` | 2.13.4 | Models, validation, camelCase aliasing |
| `jinja2` | — | Templating for exports |
| `pytest` | — | 321 tests |
| `mypy` | — | `--strict`, clean over 207 files |
| `ruff` | — | Lint + format, line length 90 |

`esprima-python` was evaluated and rejected: pure Python, last released 2020, far
too slow on a 24 MB file.

**No new dependencies without asking.** A GUI will need one; that is an open
question, not a decision.

## Inputs

Read in place from the Steam install, never copied by hand:

```
<steam library>/steamapps/common/Legends of Idleon/resources/app.asar
    distBuild/static/game/N.js          24 MB, minified   -> the code and data
    distBuild/static/game/lib/default.pak  41,363,545 B   -> every packaged asset
```

Discovery: registry `HKCU\Software\Valve\Steam` → `libraryfolders.vdf` →
`appmanifest_1476970.acf`. App id `1476970`.

`default.pak` is identified by size: it is exactly as long as the last packed asset
reaches, which is what `Pak.matches()` checks. Extracting an old bundle while a
newer game is installed must not use the installed pak.

## Outputs

```
sections/<version>/     6-9 MB    extracted JSON, one file per section
exported/<version>/
    repo/               keyed JSON per repository
    list/               ordered JSON per repository
    ts/                 TypeScript interfaces, enums, data
    logic/              58 markdown pages + _rules.json
docs/                   generated reports for a human to act on
overrides/              hand-maintained TOML
```

Both `sections/` and `exported/` are gitignored, with one exception:
`!sections/*/_manifest.json`.

## Current numbers

- 225 Python files, 14,801 lines
- 61 repositories, 4,683 rows, 12 problems (all genuine duplicate names in the
  game's own data)
- 307 sections extracted of 685 candidates
- 17,936 catalogued assets; 4,580 named (2,393 by item, 1,113 by family binding,
  1,074 by Stencyl resource table)
- 997 logic rules across 58 functions; 774 annotations
- 321 tests, `ruff` and `mypy --strict` clean

## Reference data on disk

- `C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot3.0/` — the original bot
- `C:/Users/AJZul/Downloads/IdleonWikiBot3.0-master/IdleonWikiBot3.0-master/` — a
  fork someone maintained; also holds `codefiles/idleon*.txt`, prettified bundles
  going back to 1.04. These are the **only** source of historical versions, and
  they contain no asset manifest, so asset history cannot be reconstructed.
