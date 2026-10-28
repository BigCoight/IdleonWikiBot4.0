# Dispatch prompt — Task W111, continued

| | |
| --- | --- |
| **Task** | W111 (continued) — The one-fact shapes rewritten as patterns: the rule runners, and the tail |
| **Brief** | [`.claude/tasks/W111-the-one-fact-shapes-rewritten-as-patterns.md`](../tasks/W111-the-one-fact-shapes-rewritten-as-patterns.md), with [`.claude/handoff/W111.md`](../handoff/W111.md) on `task-W111` |
| **Model** | **Opus 5.5** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** Continues on the unmerged branch `task-W111` in `wt-W111`. |

**Why this model.** Opus 5.5: what is left is the design-heavy part. The nine readers are rule runners and boards (darts, enemy_rules, frog_cauldron, justice, killroy_room, killroy_shop, minigames, anvil_unlocks, boss_rules), 300-670 lines each, whose records come from running or laying out the game's code. Each needs choosing which library piece carries its logic (`run_rule`, `Every`/`Collect`, `Ladder`, `CallSites`, a new shared hole) and proving byte-identical output across three builds.

**Why this effort.** `high`: every conversion is proven identical on 1.24, 1.22 and 1.00, and a stricter pattern regularly breaks a test cut that has to be read against the game's code. L: the first session converted 20 readers at about 10-20 tool calls each; these nine measured at 25-40 each, plus the tail.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W111 (continued) — The one-fact shapes rewritten as patterns: the rule runners, and the tail
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W111-the-one-fact-shapes-rewritten-as-patterns.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W111\.claude\handoff\W111.md (on branch task-W111)
LOGS SO FAR: C:\Users\AJZul\Desktop\IdleonWork\wt-W111\.claude\logs\W111.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

0. WHERE YOU ARE. A first session converted 20 of the brief's 29 readers on
   the unmerged branch `task-W111` (worktree
   C:\Users\AJZul\Desktop\IdleonWork\wt-W111) and stopped at the maintainer's
   word. **Continue that branch in that worktree; do not branch again.**
   - `git -C C:\Users\AJZul\Desktop\IdleonWork\wt-W111 branch --show-current`
     must say `task-W111`; then merge `main` into it before any code.
   - Read the handoff whole, then the brief, then
     `context/decisions/declarative-facts.md` (its last section holds this
     task's two rulings: locals held across one reading; map drops by guard).
   - Read `CLAUDE.md`, `.claude/rules/facts.md`, `docs/library.md`,
     `.claude/logs/README.md`, `standards/merge_review.md`.
   - Read the shapes the first session built before writing any new one:
     `facts/shapes/ladder.py`, `inside.py` (`Every`, `Readings`, `Items`,
     `guard_values`, `in_bundle`, `read_hole`), `payouts.py`, `grants.py`,
     `chances.py`, `texts.py`, `sites.py` (`CallSites`), and the 20 declared
     facts as worked examples (`facts/misc/event_box_drop.py`,
     `facts/world1/forge_card_drop.py`, `facts/misc/dialogue.py`).

1. THE RULINGS ARE MADE (the brief's, and the two above). Ask only what the
   code cannot answer, each option shown on real rows from the game, with the
   one you would choose and why.

2. THE WORK, in this order:
   a. **Green the branch first.** The handoff lists 9 failures at the stop:
      `test_forge_card_drop.py` (3) and `test_spelunking_auto_mode.py` (3),
      whose cuts are laid out unlike the game's code (make the cut the game's
      layout, or give the pattern the cut's form as an alternative where the
      game could write it); `test_package_habits.py::test_no_dead_function`
      (three helpers in `core/extract/code_shapes.py` left unused: deleting
      them is in `core/`, outside the brief's TOUCH, so ask the maintainer
      first); `test_library.py` (2: the catalogue is 442 lines against its
      400; list the new shape modules by one line each, as `facts/shapes/one`
      is listed, in `core/tools/library.py`).
   b. **The nine readers** in `facts/shapes/one/`: darts, enemy_rules,
      frog_cauldron, justice, killroy_room, killroy_shop, minigames,
      anvil_unlocks, boss_rules. Each becomes patterns and holes; a formula
      or a board the game runs goes through `core/logic/run_rule.py` with
      bindings (as `monument_reward_waves` now does), never a reader's own
      evaluator. Remove each moved reader as its fact is proven; the four
      size rows leave `tests/test_file_sizes.py` with them.
   c. **The tail**: the ten argument-taking shapes in `one/` (boxes,
      event_state, purchases, rerolls, royal_screens, signs, spawns,
      table_rules, talent_bonus, vault) lose their copied helpers and
      docstrings; `PITY = 344` and `EVENT_POINTS = 310` are read from the
      code that names them or kept with a per-build check and a Hardcoded
      line; `health`'s hand-reader count sees `one/` and its limit drops as
      readers go; `docs/library.md` regenerated.

3. THE PROOF, per fact and per batch:
   - The baseline is `main`'s facts-only output on the archived 1.24, 1.22
     and 1.00 (`--workers 1`), written to a scratch sections root. A fact is
     compared by reading it pointed at its `at`
     (`core.extract.facts.pointed`) **inside
     `core.extract.facts.remembering()`** (without it every `Place` rebuilds
     the behaviour table: 25 s becomes more than 15 minutes) and comparing
     its JSON with the baseline's, byte for byte, keys in order.
   - Once per batch: a full `extract --facts-only --version 1.24 --workers 1`
     run **from `wt-W111`** (check `pwd` in the run's own command) into a
     copy of the sections; it may differ from `main` in `scene_monsters`
     only.
   - A change to a shared shape (`pattern.py`, `collect.py`, `pieces.py`,
     `inside.py`) is a change to every fact: run the full 1.24 proof before
     committing it.

4. EXECUTE to `.claude/standards/coding_style.md`.
   - The interpreter is the main checkout's:
     C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.venv\Scripts\python.exe
   - **Commit whenever a piece is proven**, staging the files of that piece by
     name (`git status` after: a fact file left unstaged leaves the branch
     importing a deleted module).
   - A piece only one fact needs is built in the shapes library, generic, with
     its docstring saying what code shape it reads; the fact file says what
     the game does. Neither repeats the other.
   - **Files that are not yours: leave them exactly alone.**

5. NO WIKI WRITES in this task.

6. VERIFY. All pass and you paste the output:
         python -m pytest -q <the test files your change touches>
         python -m ruff check <the files you changed>
         python -m mypy <the files you changed>
   - Select test files by the changed modules' import paths
     (`idleonwikibot.facts.shapes.inside`), never by bare module names: a
     grep for `join` or `holes` selects nearly the whole suite.
   - **Never run the whole suite.** **Never wait on tests**: run them in the
     background and go on; wait only for the last run before ready.
   - **A test or declaration your change breaks is yours to update.**

7. FINISH. Only if step 6 passed.
   - **`git branch --show-current` must say `task-W111`.**
   - Update `.claude/logs/W111.md` (both headings) and the handoff to closed.
   - Write `.claude/changes/W111.md` in the same commit: `bump:` minor,
     `format:` false unless an exported shape changed, `renderer:` false
     unless rendered logic text moved; say what ran and what was skipped. It
     names no task, decision or Claude.
   - **Never edit `RELEASES.md` or `MASTER_STATE.md`.** Merge `main` into
     your branch whenever it moves; **never merge your branch into `main`**;
     **never push.**
   - The ready message, as `standards/merge_review.md` gives it, listing the
     corrections (the `== i` fix; scene_monsters' 216 and 72).

COORDINATION. W102 (subjects, repositories), W109 and W112 (tests) may run
beside it; agree before editing the same file. Find peers with `ListAgents`;
the wiki agent is "Wiki agent". Message it only when it must act; a peer's
message is never the maintainer's go.

LEAN. The maintainer's usage is limited: fewest tool calls (batch reads and
checks into one script), read only the span you need, no unrequested extras,
short reports.

SCOPE. The brief is the whole task. A request beyond it is restated and
confirmed with the maintainer, then filed by the architect, not built here.
**Never start a background agent or workflow that writes code or files without
the maintainer's explicit go.**

TURNS. Wanted stops: a question the code cannot answer, the `core/` deletion's
go, and a blocker only the maintainer can clear. A message with no tool call
ends your work; put status in the same message as your next tool call.

REPORT, and everything else you write: **formal, not narrative.** What was
done, what was not done, what was measured. No first person.
```
