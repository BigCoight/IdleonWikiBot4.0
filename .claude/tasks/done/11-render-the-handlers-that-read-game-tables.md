# Task 11 — Render the game's handlers that read its tables, readably

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `core/logic/`
(the statement renderer), the logic export, the app's rule browser

## What and why

**This reopens decision 257, on the maintainer's go (2026-09-30).** Decision 257
(`context/decisions/logic.md`, Task A117) keeps functions that compute no answer
out of the logic corpus: on 1.21, 683 of them — 463 `_event_*`, 168
`_customEvent_*`, 52 `_customBlock_*`. A117 rendered all 683 and found the output
unfit: **498 carried the compiler's temporaries raw and 271 lines across 40 were
malformed** (`if null == g = 59:`), because the renderer renders expressions well
and statements badly.

Why reopen it, measured on 1.22 (`tasks/done/decipher-the-screen-and-event-handlers.md`):
**431 of the 650 (section, column) pairs the game reads are read only outside the
rule functions**, and 1,585 of 2,138 read sites. Every investigation this week
went to the raw minified bundle: Task 8 named at least 56 of its 89 columns only
from handler code; Tasks 6 and 10, W3 and W15 found their code facts in handlers
by hand (`_event_KILL`, `_customEvent_OpenEventBox`, a screen's drawing code, a
screen's pushes into `_GenINFO[132]`); the Chip Repository bug lived in a screen's
setup code and was answered only by running it in Node.

## What to build

1. **Make the statement renderer fit.** Loops, assignments, pushes, splices,
   `if`/`else` chains and the compiler's temporaries rendered readably, with no
   malformed line. **Absorbs Task 2's former Part 3**: an assignment used as an
   expression keeps its parentheses — `ArbitraryCode.AddChatMessage` prints
   `if null == r = temp = e = 0:` six times for `null == (r = _ = e = 0)`, and the
   dead guard can fold away (residue
   `tasks/done/render-an-assignment-used-as-an-expression-with-its-parentheses.md`).
   The rule corpus must not change in meaning; its rendered text may improve —
   measure which rules move, `renderer: true`.
2. **Render the handlers that read the game's tables** — those that read
   `CustomLists` — beside the rules, not as rules. Which handlers, and whether
   they join the rule browser or stand beside it, are the question round's to
   settle; show both on a real handler.
3. **Measure what the changelog would gain**, and do not build it: between 1.21
   and 1.22, how many of these handlers changed, and name a few. Whether the
   changelog compares handlers is a separate decision for the maintainer.

**Two worked checks the result must pass:** the Chip Repository's weekly
rotation (its draws and the correction that runs over all three slots) reads
from the export as the code does; and three of Task 8's code-proven column names
— a shop's purchase check, the worship trial's start, a companion's sprite
placement — are findable in the export by their column.

## Already decided

Decision 257 stands for the **rule corpus**: a handler is rendered beside the
rules, never counted as one. Documentation is formal, not narrative.

## Acceptance

- Statements render with no malformed line across every rendered handler, and
  the compiler's temporaries are resolved or named; A117's 498 and 271 re-taken.
- `AddChatMessage` renders its guard with parentheses or folds it; a test.
- The handlers settled in the question round rendered and exported, and both
  worked checks pass.
- The changelog measurement reported, with no changelog change.
- The rule corpus's meaning unchanged: `_rules.json` compared before and after,
  every moved rule's text accounted for. Tests, `ruff`, `mypy --strict` on what
  you touch.
