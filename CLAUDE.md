# IdleonWikiBot

Reads the Legends of Idleon game files, exports them as typed JSON, and keeps the Idleon wiki (idleon.wiki) in step. Run it with `python -m idleonwikibot <command>`; `docs/commands.md` lists them.

## Layout

- `idleonwikibot/models/`, `repos/`, `overrides/`: what a person adds to. A model is one row's type, a repository reads one section into models, an override is hand-kept data with the check it rests on.
- `idleonwikibot/facts/`: values the game holds in code, read by shapes and hand readers.
- `idleonwikibot/subjects/`: one wiki page's data (`data.json` tables), built from repositories and facts.
- `idleonwikibot/core/`: the machinery (`extract`, `logic`, `export`, `store`, `wiki`, `cli`, `tools`, `diff`).
- `archive/` (captured builds), `generated/` (rebuilt output: one folder, the main checkout's; a worktree reads it in place and writes only its overlay, `generated/branches/<branch>/`), `wiki/` (handed-over wiki pages), `docs/` (the manual), `.claude/` (tasks, decisions, standards, rules).
- Pipeline: extract writes `generated/sections/<v>/`; repositories export `generated/exported/<v>/`. A repository never reads the bundle; a model never reads a repository; the wiki side reads repositories, never raw sections.

## The seams: extend these, never copy them

| For | Use |
| --- | --- |
| Game text | `models/_core/types.py`: `GameText` (`str(text)` reads, `.raw` ships), `spaced(text)` for underscores only |
| Numbers on a page | `core/wiki/numbers.py`: `figure`, `whole_or_float`; the wiki's `{{Numdisplay}}` and `{{Chancedisplay}}` |
| Facts in the game's code | a shape (`facts/shapes/`, `/capture`); a hand reader only through `core/extract/code_literals.py` and `nodes.py` |
| A rule's formula | a rules fact run against its build (`GameRule.at`, `core/logic/rule_environment.py`), declared on a repository's rows (one `Rule` with a `Mode`: `repos/_core/rule_declaration.py`); never a binding or a regex over code |
| Where anything lives | `overrides/layout/places.toml` |
| A wiki table | `Subject`, `Table` (`core/wiki/subject.py`) and `Module:GameTable` |
| Reading or writing the wiki | `core/wiki/client.py`, `sandbox_write.py`, `handover.py`, `files.py` |
| Names, lists, pictures | `core/text.py`, `core/wiki/words.py`, `core/wiki/files.py` |
| An override | a file in the `overrides/` folder whose kind of claim it makes (`repos/_core/overrides/loader.py` reads where it is), with a check against each build |
| Tests | cuts (`cut`, `cut_build`, `tmp_build` in `tests/conftest.py`) for exact values; `newest` for invariants |

Before writing a helper, search `docs/library.md` (every shared function by need, written by `library`); `tests/test_banned_patterns.py`, `test_identical_functions.py` and `test_package_habits.py` fail a copy and name the helper to use. A missing piece is added to the library with a test, not copied into one subject. Read the value from the game before typing it; a typed value needs its check.

## Rules

- Python files stay under 400 lines and functions under about 60; `tests/test_file_sizes.py` holds the only exception list, and it only shrinks.
- Fail loudly: a section that cannot be read is recorded with its reason; no plausible stand-in for a real value.
- Run only the test files a change touches (`python -m pytest -q <files>`), then `ruff check` and `mypy` on the changed files. Never start the whole suite unasked.
- No test names a build number; tests assert what holds on every build, or exact values in a cut kept with the test.
- Nothing is written to the wiki, run on a schedule, or started automatically without the maintainer's go, each time.
- Nothing shipped (code, comments, docs, wiki text, edit summaries) names a task, a decision number or an assistant.

## A task

A session told `Do task <id>, go.` (an id is a kind letter and a number: `W1`, `C2`, `D1`) reads `.claude/WORKER.md` (the standing rules for every task) and then its brief, `.claude/tasks/<id>-*.md`, before anything else.

## Where the rest is

- Area rules: `.claude/rules/` (`facts`, `subjects`, `repositories`, `wiki`, `tests`), each opening with its seam.
- Standards: `.claude/standards/` (`coding_style`, `architecture_patterns`, `wiki_editing`, `merge_review`).
- Decisions and what was measured: `.claude/context/decisions/`; the manual: `docs/`.
