# Task W101 — Split the long files and move every layer to area/system

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: no Python file over 400 lines outside the shrinking exception list, and `models/`, `repos/` and `subjects/` under `<area>/<system>/` from `places.toml`.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md) (the rulings), [`context/review/register.md`](../context/review/register.md) findings **L2-L6, E1-E3** (each finding's Now / After / Risk is the spec), [`standards/merge_review.md`](../standards/merge_review.md) (the merge gate and your two logs).

- L2-L4: split the core library's largest files, classes over 300 lines and functions over 60, by what their parts do, before the move (`core/` is not moved).
- E2: a subject declares its place, checked against what it reads.
- E1, E3: the move, one area per commit, in the register's order; repositories declared in `facts/` move to their places; every key naming a moved path rewritten (`constants.toml`, `_reads.json`, `port_map.toml`, `renamed.toml`).
- **A split is also a constants pass.** When a file is split, every literal in it is classified before it moves: a read from the game (a shape or `run_rule`), a game claim in `constants.toml` with a check, or a named bot parameter in its system's one constants place. No literal moves to a new file unclassified; the classifications are listed in the commit body and your Hardcoded log. Output stays identical: a read that would change a value is reported, not applied.
- **The 46 groups of identical functions `review-measure` still finds** (W100's log): `_built` in 17 subjects becomes a `Subject` default, `own_curve` in 21 models a shared default, `_entry` in 10 rules repositories a rules-repository base, and the rest likewise, each its own commit proven with `output-compare`. `review-measure` lists none at the end.
- `tests/test_override_claims.py::test_no_build_contradicts_a_recorded_index` fails on main: `Research[63]` (`VaultUpgMaxLV_most`) is claimed on builds whose section has 63 entries. Bound the claim to the builds that hold it.
- L5, L6: the repository, model, subject and test files over 400 lines split in their new places; the exception list shrinks with each split.
- Each restructure is its own commit, proven by identical output: the newest build's export and every `wiki-data` page's JSON byte-for-byte equal before and after (write both to a scratch folder on `main` before you start, compare after each commit, name the compare in the commit body).

READ: the register's sections 4 and 5; `idleonwikibot/repos/places.py`; `idleonwikibot/overrides/layout/places.toml`; `idleonwikibot/repos/registry.py`.

TOUCH: `idleonwikibot/**`, `tests/**`.

NOT: Behaviour changes of any kind; the overrides (W100). Starts after W98 and W100 are merged.

OPEN QUESTIONS: none; a finding the code contradicts goes to the master with the evidence.

DONE WHEN: every finding above is done or reported with why not; the touched tests and the size test pass; the identical-output compare is named in each restructure commit; `.claude/logs/W101.md` is written; the ready message is sent in the form [`standards/merge_review.md`](../standards/merge_review.md) gives.

HANDOFF: when a session's context runs low, stop at a green commit and write `.claude/handoff/W101.md` on the branch: the areas and splits done (with their `output-compare` results), the one in progress and its next step, the exception list's current length, the baseline commit the compares run against, and anything learned that the brief does not say. Commit it, push the branch, and send `W101 HANDOFF task-W101 <head>`. The next session opens the handoff first, then the brief, and continues on the same branch.
