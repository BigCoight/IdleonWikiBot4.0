# Task W107 — Every fact declarative, read through one shapes library

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: a fact says what it reads from the game's code in a few declared lines, through one shapes library; no fact re-solves finding, ordering, reading or reporting by hand.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md), [`standards/merge_review.md`](../standards/merge_review.md).

Measured 2026-10-27 (238 fact files): 96 facts hand-write a `read_...` function, the rest are declarative (`Pieces`, as `facts/world5/hole/justice_endings.py` is, about 3 times shorter). Copied helpers: `_record` in 86 facts, `_number` 8, `_whole` 6, `_tested` 6, `_read` 5 (+1 named `_read` defining "every match with its holes read"), `_branch` 5, `_screen` 2. `FactNotFound(f"...")` hand-written in 112. `Int(0, 9999)` bounds in 19. `_GenINFO` positions worked out by hand in 14. The maintainer's example, `facts/weeklyboss/weekly_shop_picks.py` (156 lines), uses three ways to search code in one file (tree-sitter query strings, the pattern language, a hand-walked tree), works out "the Nth push onto `_GenINFO` after it was emptied" with `start_byte` arithmetic, returns a dict and restates it as a model, and stores game expressions as text.

- **One way to search code.** The shapes library (`facts/shapes/`) is the way; a fact writes no tree-sitter query string and walks no tree by hand. The library gains what facts keep writing: every match with its holes read (`_read`), a behaviour or screen found by what its code names (`_screen`, `behaviour_prototype`), the entries pushed onto a list after it is emptied (`ListPushes("_GenINFO")`), "exactly once" with its standard refusal.
- **The model is the record.** A shape builds the fact's `gives` model straight from its holes; the 86 `_record` functions and the dict-then-model duplication go.
- **Formulas and expressions are rules, not text** (a rules fact, per the subject design); `weekly_shop_picks`' picks become rules a subject evaluates.
- **Holes take no invented bounds**: a bound is what the game's code fixes, or none.
- **Standard refusals**: the library words "pattern X matched N times, wanted 1" (with where); facts stop composing their own.
- **Every one of the 96 hand-written readers becomes a declaration** (the maintainer, 2026-10-27: no exception list); a shape used by one fact only is built where it is needed, in the library.
- Each fact proven by the facts output being identical (`extract --facts-only` on the newest build and two older ones, compared); tests per `standards/merge_review.md` ("How a worker tests").

- **Long functions in facts** (W101's L4 list) are split here, as each fact becomes declarative.

READ: `docs/library.md`; `idleonwikibot/facts/shapes/` (`pieces.py`, `pattern.py`, `holes.py`, `anchors.py`); `idleonwikibot/core/extract/facts.py`; `facts/world5/hole/justice_endings.py` (the target shape); `facts/weeklyboss/weekly_shop_picks.py` (the example to convert first).

TOUCH: `idleonwikibot/facts/**`, `idleonwikibot/core/extract/facts.py`, `idleonwikibot/core/extract/code_literals.py`, `tests/**`.

NOT: repositories and subjects (W102); a fact's value changing (identical output).

OPEN QUESTIONS: show the maintainer `weekly_shop_picks` and two more converted, before and after, before going wide.

HANDOFF: several sessions; at low context write `.claude/handoff/W107.md` (facts done, the next, the library pieces added, the baseline), commit, push, send `W107 HANDOFF task-W107 <head>`.

DONE WHEN: every fact is declarative or on the named list; the library holds the shared pieces with tests; facts output identical on the three builds; docs and `docs/library.md` updated; `.claude/logs/W107.md` written; the ready message sent in the form `standards/merge_review.md` gives.
