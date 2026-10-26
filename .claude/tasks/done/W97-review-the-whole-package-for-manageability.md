# Task W97 — Review the whole package for manageability (review only)

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: a findings register of everything that makes the package hard to manage, ranked by payoff, for the maintainer to rule on before any fix. **No code changes.**

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md) (the answers and the measurements), [`standards/merge_review.md`](../standards/merge_review.md) (the checks every finding is judged against), [`standards/coding_style.md`](../standards/coding_style.md).

**Scope: everything, not the examples.** Every Python file in `idleonwikibot/` and `tests/`, every override file, and the Lua modules and stylesheets in `wiki/`. The cases named below (the `said()` copies, the bonus system, the largest files) are where to start and how big the problem is, not the list: every repeated pattern, every hardcoded value and every long file anywhere in that scope is a finding. The register opens with a coverage table: each package folder, its file count, and how many findings it holds, so a folder with none was read and found clean, not skipped.

What the register covers:

- **Repetition.** Every helper or pattern that re-implements another, in any layer (Python, Lua, tests): the 37 `said()` copies beside `GameText`, the other `_text` / `_plain` / underscore replacers (155 in 125 files), and any other pattern found more than twice. Name the one shared version each should become, and where it lives.
- **Hardcoded values.** Literals the code could read from the game, a section or another repository: counts, lists, indexes, labels, names, anywhere in scope. Start with `subjects/bonuses.py` (737 lines) and `core/bonuses/` (2,697 lines), then every other file. Each finding says whether the value is needed; if it is, where it is centralised.
- **Overrides.** Every one of the 143 TOML files under `idleonwikibot/overrides/`: what it controls, who reads it, whether the game now gives the value, and whether its rows carry evidence and a per-build check. Propose a README per override folder that says what each file controls.
- **Long files.** Every Python file over 400 lines (63 are over 500), with the split each should take, by what its parts do.
- **Layout.** The move of `models/`, `repos/` and `subjects/` to `area/system/` from `places.toml`: the target tree, the files without a place, and a move order that keeps each step behaviour-preserving.
- **Folders.** Who reads `wiki/`, `item-pages/`, `reports/`, `.claude/scratch/` and `outside_data/`, and what each would cost to fold or drop. The maintainer decides.
- **The bot docs.** What `CLAUDE.md`, `.claude/standards/` and `.claude/context/` would look like as a short knowledge index plus area rules that name their seams (the shared mechanism to extend instead of copying), per the playbook.

READ: the two RULES files above; `idleonwikibot/models/types.py` (`GameText`); `idleonwikibot/overrides/README.md`; `idleonwikibot/repos/places.py`; `idleonwikibot/overrides/layout/places.toml`.

TOUCH: `.claude/context/review/register.md` (the register) and `.claude/logs/W97.md` (the two logs). Nothing else.

NOT: fixes of any kind, moves, renames, deleted files. The fix tasks come after the maintainer's rulings.

Each finding, one block:

```
### R<n>. <title>
Files: <paths>
Now: <what repeats, is hardcoded, is too long, or is misplaced; counts>
After: <the shape it takes; the shared piece and where it lives>
Payoff: high | medium | low, and why
Effort: S | M | L
Risk: <what could change in the output; how identical output is proven>
```

Ranked by payoff within each section, with a one-screen summary at the top: the findings by section, and the order the fix tasks should run.

OPEN QUESTIONS: none. Facts are found in the code; decisions go in the register for the maintainer.

DONE WHEN: the coverage table names every folder in scope; the register covers every section above; every Python file over 400 lines and every override file is named in it; the summary is on top; the logs are written; the branch holds only the two files; the ready message is sent in the form `standards/merge_review.md` gives.
