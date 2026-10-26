# Task W99 — The Lua modules' shared helpers, numbers and world names, in one batch

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** M

GOAL: every Lua copy of the argument helpers, the number writers and the typed world names folded into `Module:GameTable` and one published list, saved as one sandboxed batch.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md) (the rulings), [`context/review/register.md`](../context/review/register.md) findings **R4 (Lua), R6, H3 (Lua), H5** (each finding's Now / After / Risk is the spec), [`standards/merge_review.md`](../standards/merge_review.md) (the merge gate and your two logs).

- R6: `T.text`, `T.given`, `T.blank` in `Module:GameTable`; the 17 `value` copies and the `given` and `blank` copies dropped.
- R4 (Lua): `T.figure` and `T.commas`, positional per the ruling; the 11 local `figure`s and the 31 modules' own writers use them.
- H3, H5: world names and the game facts the Lua modules type, read from one published list (`places.toml` through a data page); `Yum-Yum Desert` everywhere.
- One batch: each module drafted on a sandbox copy and rendered, a red/green change list for the maintainer; `Module:GameTable` saved first and once, then each module once, with a go per the guide.
- Each restructure is its own commit, proven by identical output: the newest build's export and every `wiki-data` page's JSON byte-for-byte equal before and after (write both to a scratch folder on `main` before you start, compare after each commit, name the compare in the commit body).

READ: the register's R4, R6, H3 and H5; the guide's sandbox and widely-used-page rules; `wiki/Module_GameTable.lua`.

TOUCH: `wiki/*.lua`, the data page carrying world names and its subject.

NOT: Python helpers (W98). No module saved before the maintainer's go on the change list.

OPEN QUESTIONS: none; a finding the code contradicts goes to the master with the evidence.

DONE WHEN: every finding above is done or reported with why not; the touched tests and the size test pass; the identical-output compare is named in each restructure commit; `.claude/logs/W99.md` is written; the ready message is sent in the form [`standards/merge_review.md`](../standards/merge_review.md) gives.
