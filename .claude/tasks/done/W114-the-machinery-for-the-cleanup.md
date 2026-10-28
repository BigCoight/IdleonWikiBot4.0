# Task W114 — The machinery for the cleanup

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: everything a worker needs so that a repository or subject is written as declarations, never as hand plumbing, and so that the shortcuts fail a check instead of reaching review. After this task, rebuilding a subject is mostly deleting code. The maintainer, 2026-10-28: two days and half a week's usage went on workers moving hand work between layers (subjects → views → `Shown` → repositories) because the pieces below did not exist.

RULES: [`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md) (the rules as they stand; frozen); [`standards/merge_review.md`](../standards/merge_review.md), "How a worker tests": never wait on tests.

**Branch from `main`.** `task-W113` stays unmerged as the "before": read it for what each Caverns, Arcade and Bonuses table needs (`.claude/handoff/W113.md` there), and carry over only the library pieces named below, each with its test. Never merge that branch.

## The diagnosis (measured at filing)

`core/logic/run_rule.py` evaluates a rule "with every term looked up in the caller's bindings"; an unbound read refuses. So every caller hand-feeds every value a rule reads. On `task-W113` every binding falls into four kinds:

| A rule reads | Example (`task-W113`) | Today |
| --- | --- | --- |
| Game data tables in the build | `CustomLists.h.HoleFountUPG` rebuilt in `FountainResourceRepo`; `RandoListo2[14]` in `CoveShapeRepo`; `HolesInfo` | the caller rebuilds the table from repository rows and feeds it back |
| Save state | `Holes[22][t]`, Cove discounts at 0, the tutorial flag `-1`, `Holes[9][20+k]` | zeros and flags typed per rule; slots named in `names/save_indexes/` for a few |
| Another rule | `Holes("GambitPtsREQ",t,0)` inside `GambitBonuses`; the `answered("Holes", …)` workaround | answered by hand per call |
| The page's own input | `L`, `gambitPoints` | correct: the only binding that should exist |

## The machinery, in order

1. **Rule inputs are facts, then one runner** (the maintainer, 2026-10-28: the game's rules are already facts; what is missing is where each term they read comes from, and that is read from the same code).
   - **1a. Rule facts declare their inputs** (`facts/`, through the shapes library): when the facts reader reads a rule, it classifies every free term as game data (which section of the build: `CustomLists.h.HoleFountUPG`, `RandoListo2`, `RANDOlist`, `HolesInfo`, `NinjaInfo`…), save (a slot named through `names/save_indexes/`), a call to another rule (another branch of the same dispatch: `Holes("GambitPtsREQ",t,0)`), or an argument (`t`, `i`, `L`). A term of none of these kinds is refused with its name. Never hand-coded per rule.
   - **1b. One runner** (`core/logic/run_rule.py`) evaluates any rule fact against a build from that declaration: game data read from the build's sections or repositories; save values from **a fresh-account profile** (one declared file beside `names/save_indexes/`, each slot's value for a new account, checked per build); calls run the other branch, so `answered`/`answering` go; each run has its own scratch map (from `task-W113` 72e1b52db). Only the page's own inputs are passed in. A typed value a rule still needs is `pending(..., why="fact: …")` in one place.
2. **Repository kinds as declarations** (`repos/_core/`): a repository names only which rule goes with which row; where the game's dispatch is keyed by the row's own index, that link comes from the fact. `Priced(rule, over=<repo>, args=(fields…), level="L")` (a calculator formula as a column, rendered by the formula writer), `Stepped`/`Sampled` (a rule over a range, `shown=` for the screen's rounding), `Join(…, on=)`, `per_level` (a probe), and Combined declared from them. A repository whose `build()` loops or binds by hand goes on one exception list in its check, which only shrinks.
3. **Subject declarations** (`core/wiki/`): from `task-W113`, `Table`/`Keyed`/`Values` with `key=`, `group=`, `under=`, `where=`, `order="<field>"`, `names={…}`; `Shown` limited to display columns. **Typed curves**: one published curve model by kind; no curve as `dict[str, Any]`.
4. **Checks that fail the shortcuts**, each naming the home of what it found, with today's counts as ratchets in `health`:
   - the subject-shape check from `task-W113` (fac911cba);
   - **outside `facts/` and the names overrides**: no string literal holding game code (`Name[12]`, `Holes("…")`, `CustomLists`, `DNSM`, `OptionsListAccount[`), no binding dict passed to a rule, no `getattr`/`hasattr`, no `round(`/`or ""` in a repository;
   - a repository of a declared kind with a hand `build()` fails.
5. **Scaffolds**: `new-subject` and a `new-repo` write the declared shapes, so a worker starts from the right form.
6. **The worker's loop, in seconds** (with W112's work): one command, `python -m idleonwikibot check [files]`, runs ruff and mypy on the changed files, the guard checks on the cached scan, and only the tests that import the changed modules (by the import graph), in-process; and `output-compare --subject <Name>` reads one data page from cached facts. Target: a typical change's `check` under 30 s, a subject's compare under 2 minutes, measured before and after. `docs/guide.md` gives the loop: `check` after a piece, compare once per subject, the touched tests once at READY, all in the background.

## Proof (shown to the maintainer before anything else uses it)

- From `main`, the Caverns' four cost rules (`Cost_FountainUPG`, `Cglunko_upgCost`, `GambitBonuses`, `MeasurementCost`) and two grid rules (`WellOpal_cost`, `VillagerExpREQ`) run through the environment with **no binding but the page's input**, each a one-line declaration; their values equal `task-W113`'s and the live `Module:Caverns/data.json` for 1.24.
- A side-by-side for the maintainer: each of those repositories on `task-W113` (before) and as declared (after), with line counts.
- The new checks run on `task-W113` fail with counts; on the proof's code they pass.
- `check` and the subject compare meet their timings.

READ: `facts/rules.py`, the shapes library (`facts/shapes/`), `core/logic/run_rule.py`, `repos/_core/`, `core/wiki/{subject,table,row,sampled,curves}.py`, `overrides/names/save_indexes/`; on `task-W113`: `.claude/handoff/W113.md`, `repos/_core/rule_steps.py`, `models/_core/priced.py`, `core/tools/checks/subject_shape.py`, the Caverns repositories; `docs/library.md`.

TOUCH: `facts/rules.py` and the rule facts' shapes (inputs declared), `core/logic/`, `repos/_core/`, `core/wiki/`, `overrides/names/save_indexes/`, `core/tools/checks/`, `core/cli/`, their tests, `docs/`, `.claude/rules/`.

NOT: rebuilding subjects or repositories beyond the proof (a later task, on this machinery); fact readers (W111, paused); wiki writes.

OPEN QUESTIONS: the fresh-account profile's values where the game has no obvious "new account" value; ask on real slots.

DONE WHEN: the proof is shown and signed off; the checks and ratchets are on `main`; `check` and the subject compare meet their timings; `.claude/logs/W114.md` written; the ready message sent in the form `standards/merge_review.md` gives.
