# Task W129 — State the rule, not the task or decision number

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M · **Touches:**
comments and strings across `idleonwikibot/`, `tests/`, `docs/`, `README.md`,
`wiki/README.md`, `RELEASES.md`, `core/store/release.py`, `.claude/changes/README.md`

## What and why

The maintainer, 2026-10-04: **"no task number and no decision numbers in
changelogs or anywhere."** The numbers point into `.claude/`, which readers of
the code, the changelog and the wiki don't have, so the text has to stand on its
own. In place of "Decision 257 keeps handlers out of the rule corpus", write the
rule itself: "a handler is rendered beside the rules and never counted as one".

**Scope, chosen by the maintainer: shipped text only.** That is code, comments,
override files, tests, docs, `README.md`, `RELEASES.md` and the change fragments
that become release notes. Commit messages and everything else under `.claude/`
(board, briefs, prompts, decisions, state) keep their numbers. The wiki side is
already done (`44dd7676`).

Measured on main, 2026-10-04, with the pattern
`[Cc]laude|\bW[0-9]{1,2}\b|[Dd]ecisions? [0-9]+|\bTask [0-9]+|\btask [A-Z]?[0-9]+`:

| Where | Files | Lines |
|---|---:|---:|
| `idleonwikibot/` (`.py`, `.toml`) | 42 | 82 |
| `tests/` | 28 | — |
| `docs/`, `README.md` | 4 | — |
| `RELEASES.md` | 1 | 54 |

Some examples:
- `core/logic/handlers.py`: "Decision 257 keeps handlers out of the rule corpus"
- `core/export/images.py`: "decisions 125, 128"
- `overrides/names/port_map.toml`: "decision 3 -- wiki-scraping repos", in
  several reason strings
- `overrides/tables/enemy_pages.toml`: "(task W15)"
- `core/wiki/data_pages.py`: "W20's worktree"
- `core/tools/reports/question_renderers.py`: a `\.claude` pattern, which may be
  a legitimate filter
- `RELEASES.md`: "Decision 95", "decision 46", "Decision 96", "(decision 102)"
- `wiki/README.md` lines 171 and 175: `.claude/scratch/w5_help_index.py` and
  `w5_check_help.py`, which are task-numbered `.claude/` paths in a shipped doc.
  If the scripts are still needed, they move out of `.claude/scratch/`. That
  move is the wiki agent's, so ask it; otherwise the lines go.

**False positives:**
- A game world, `W1`–`W7` (`Bronze Chest(W1)`), is not a task.
- A string the game ships is quoted as it is.
- Some `W8`-style matches are ambiguous (`core/extract/tome_rules.py:8`); read
  each one.

## What to build

1. **The sweep.** Replace each task or decision reference with the rule it
   points at, read from `.claude/context/decisions/` or the brief. Where the
   reference only names who did the work ("added in Task 12"), delete it.
   Comments follow `documentation-is-not-narrative`: they state rules, not
   stories. The files under `core/wiki/` are the wiki agent's, and it asked for
   this sweep, so they are in scope; touch only the references.
2. **`RELEASES.md` is rewritten once.** The maintainer approved this
   (2026-10-04) as the one exception to never editing it. Rewrite only the 54
   reference lines: version numbers, dates and the meaning of each entry stay.
3. **The fragments and the release tool.**
   - A fragment's body becomes release text, so it is checked.
   - The `task:` front matter and the file name may keep a task name: neither
     is published. Confirm this by reading what `core/store/release.py` writes.
   - `.claude/changes/README.md` states the rule.
   - `release` refuses a fragment whose body matches the pattern, naming the
     line, the way it refuses a fragment with a missing block.
4. **A check that fails on the pattern** over the shipped files listed under
   Scope. It allows a game world (`W1`–`W7` where the text is about worlds; the
   round settles how) and the game's own strings, through a short allow-list
   with a reason per entry.

## Questions for the round

- How does the check tell a game world `W3` from task W3? Show the rule on the
  real matches.
- `question_renderers.py`'s `\.claude` pattern: is it a filter that has to stay?

## Acceptance

- The check passes on main, with its allow-list. Each allowed entry has a
  reason.
- `RELEASES.md` has no task or decision references; its versions, dates and
  entry meanings are unchanged (show the diff of one rewritten entry).
- `release` refuses a fragment that cites a task; a test covers it.
- No behaviour changes: only comments, strings in reasons and docs move. Where
  an exported override reason string changes, list it.
- The touched tests, `ruff`, and `mypy --strict` on the Python you touch.
