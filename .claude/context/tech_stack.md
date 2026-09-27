# Tech stack

**Python 3.13**, venv at `.venv/`. On Windows the interpreter is
`.venv/Scripts/python.exe`.

**Not pip-installable, and needs no install step.** The whole codebase is one
package and the command is `python -m idleonwikibot <command>` — `-m` puts the
working directory on `sys.path` by itself (decisions 5, 102).

## Dependencies — five, and no more without asking

| Package | Why |
| --- | --- |
| `tree-sitter` + `tree-sitter-javascript` | parses the 24 MB minified bundle |
| `pydantic` >=2.9 | models, validation, camelCase aliasing |
| `Jinja2` | templating for exports and the app |
| `Pillow` | sprite animation only (decision 134) |

Dev: `pytest`, `mypy` (`--strict`), `ruff` (lint + format, **line length 90**).

**No new dependency without asking.** Pillow is the only one ever taken by
decision rather than necessity, and numpy and OpenCV were **measured** unnecessary
rather than assumed to be.

`esprima-python` was evaluated and rejected: pure Python, last released 2020, far
too slow on a 24 MB file.

**Node** is required by `harness/` — running the game's own functions offline —
and by nothing else.

## Inputs

Read in place from the Steam install, never copied by hand:

```
<steam library>/steamapps/common/Legends of Idleon/resources/app.asar
    distBuild/static/game/N.js             ~24 MB, minified -> code and data
    distBuild/static/game/lib/default.pak  ~41 MB           -> every packaged asset
```

Discovery: registry `HKCU\Software\Valve\Steam` → `libraryfolders.vdf` →
`appmanifest_1476970.acf`. App id **1476970**, depot **1476971**.

**`default.pak` is identified by size** — it is exactly as long as the last packed
asset reaches, which is what `Pak.matches()` checks. **Extracting an old bundle
while a newer game is installed must not use the installed pak.**

## Outputs

```
generated/sections/<version>/   extracted JSON, one file per section
generated/exported/<version>/
    repo/  list/  ts/  logic/  images/  changelog/
generated/exported/latest/      committed; git diff = what the patch changed
generated/cache/                unpacked images, re-derived captures
archive/                        NOT regenerable -- see state/archive.md
outside_data/                   saves and recorded answers, committed
docs/                           generated reports for a human to act on
idleonwikibot/overrides/        hand-maintained TOML (decision 115)
```

`generated/` is gitignored except `exported/latest/`, and **the `.gitignore`
spells the contents out** — git will not descend into an excluded directory to
find a re-included child (decision 141).

## Reference data on disk

| Path | What it is |
| --- | --- |
| `Desktop/IdleonWork/IdleonWikiBot3.0-master/` | **the port source and the coverage denominator** (decision 53) — a fork, a strict superset of the maintainer's own tree |
| `Desktop/IdleonWork/IdleonWikiBot3.0/` | the maintainer's own 3.0, stopped at the 2.28 era |
| `Downloads/idleon-efficiency-main/` | a working site that reads the cloud save — **a second opinion on save indexes, never a source** (decision 76c) |
| `D:/Projects/GIT/IdleonSprite/` | the sprite-to-GIF tool this project replaced |

The fork also holds `codefiles/idleon*.txt`, prettified bundles back to 1.04.
**They were once believed to be the only source of historical versions; Task A32
disproved that** by recovering 49 builds from Steam — with their paks, which the
codefiles have never had.
