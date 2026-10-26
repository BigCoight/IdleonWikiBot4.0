# Task W100 — Overrides explained, checked and read from the game; hardcoded values centralised

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: every override file says what it controls and carries its check; overrides the game now holds are read from it; every hardcoded value the register lists is read or centralised.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md) (the rulings), [`context/review/register.md`](../context/review/register.md) findings **O1-O6, H1, H2, H3 (Python), H4, H6, H7** (each finding's Now / After / Risk is the spec), [`standards/merge_review.md`](../standards/merge_review.md) (the merge gate and your two logs).

- First, from W98's log: an `output-compare <commit>` command that builds a commit in a detached worktree, writes its export and `wiki-data` pages to a scratch folder, and diffs them against `main`'s (ignoring code hashes in `wiki/_reads.json`, copying `generated/exported/<v>/wiki` before the next run). Every restructure here and in W101 proves itself with it. Also the identical-function finder as a read-only `review-measure` command in `core/tools/checks/`, and fold the pairs W98 found (`_conjoined`, `_operator`, `_on`, `_raises`, `_spelled`, `_said` in four facts; `subjects/killroy.py`'s `said` as a `spaced` option for joined lines).
- O1, O2: a README per override folder saying what each file controls and who reads it; every file states its check, and a test refuses one that states none.
- O3: per the ruling, rows equal to the game's text dropped, the rest kept with evidence; cauldrons through a shape. List each file's outcome at merge.
- O4: `repos/overrides.py` (1,549 lines) split into one loader per override kind.
- H1, H2: the bonus system's typed values and the 79 pending constants, each read from the game or a repository, or centralised in one named place with its reason. The bonus system first.
- Beyond the register's list: every literal in a file you touch that is a game value (a count, index, list, label, name or rate) and is not in `constants.toml`. `constants.toml`'s guard covers named module constants (373, 79 still pending); an inline literal escapes it. Each one becomes a read, a game claim with a check, or a named bot parameter, the same way. Record each in your Hardcoded log.
- H3 (Python), H4, H6, H7: world names from `places.toml`, game names from the game, the `850px` breakpoint and the hex colours each defined once.
- Each restructure is its own commit, proven by identical output: the newest build's export and every `wiki-data` page's JSON byte-for-byte equal before and after (write both to a scratch folder on `main` before you start, compare after each commit, name the compare in the commit body).

READ: the register's sections 2 and 3 with its full override table; `idleonwikibot/overrides/README.md`; `idleonwikibot/repos/overrides.py`.

TOUCH: `idleonwikibot/overrides/**`, `idleonwikibot/repos/overrides*`, the subjects and core files the findings name, `tests/**`.

NOT: Lua (W99); file splits other than `repos/overrides.py`, and the layout move (W101). Starts after W98 is merged.

OPEN QUESTIONS: none; a finding the code contradicts goes to the master with the evidence.

DONE WHEN: every finding above is done or reported with why not; the touched tests and the size test pass; the identical-output compare is named in each restructure commit; `.claude/logs/W100.md` is written; the ready message is sent in the form [`standards/merge_review.md`](../standards/merge_review.md) gives.
