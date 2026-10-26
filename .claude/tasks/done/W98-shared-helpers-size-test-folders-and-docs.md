# Task W98 — Shared helpers, the size test, folders and docs

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** L

GOAL: the register's shared pieces, its size test, its folder rulings and the docs index, with no change to any page except numbers written as exponents today.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md) (the rulings), [`context/review/register.md`](../context/review/register.md) findings **R1, R3, R4 (Python), R5, R7, R8, R9; L1; F1, F2, F3; G1, G2, G3** (each finding's Now / After / Risk is the spec), [`standards/merge_review.md`](../standards/merge_review.md) (the merge gate and your two logs).

- R1: one `spaced(text)` beside `GameText`, `said()`'s exact form; every copy (41) imports it.
- R4 (Python): one positional writer in `core/wiki/numbers.py`; every `.10g` / `.14g` / whole-or-float copy uses it. Its own commit, after the identical-output ones: list every value whose text changes, from the compare.
- L1: a test that fails on any Python file over 400 lines, with today's files over it named in one exception list that only shrinks.
- F1, G3: drop `item-pages/`, `.claude/scratch/` and the finished `drafts-<task>` folders. F2, F3: the question list into `idleonwikibot/reports/`, `outside_data/` under `tests/fixtures/`, every reader's path updated (`paths.py`).
- G1, G2: `CLAUDE.md` at the root, at most 80 lines, with the seams; one area rule per area naming its seams. The maintainer reviews both at merge.
- Each restructure is its own commit, proven by identical output: the newest build's export and every `wiki-data` page's JSON byte-for-byte equal before and after (write both to a scratch folder on `main` before you start, compare after each commit, name the compare in the commit body).

READ: the register's sections 1 (Python findings), 4 (L1), 6 and 7; `idleonwikibot/models/types.py`; `idleonwikibot/core/wiki/numbers.py`; `idleonwikibot/paths.py`.

TOUCH: `idleonwikibot/**` for the listed findings, `tests/**`, `CLAUDE.md`, `.claude/rules/`, the dropped and moved folders.

NOT: Lua (W99), overrides and hardcoded values (W100), file splits and the layout move (W101). No wiki write: the number change reaches the wiki through the next data send, with a go.

OPEN QUESTIONS: none; a finding the code contradicts goes to the master with the evidence.

DONE WHEN: every finding above is done or reported with why not; the touched tests and the size test pass; the identical-output compare is named in each restructure commit; `.claude/logs/W98.md` is written; the ready message is sent in the form [`standards/merge_review.md`](../standards/merge_review.md) gives.
