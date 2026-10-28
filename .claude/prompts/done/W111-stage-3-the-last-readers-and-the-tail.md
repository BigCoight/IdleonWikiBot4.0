# Dispatch prompt — Task W111, stage 3

| | |
| --- | --- |
| **Task** | W111 (stage 3) — The last four readers as patterns, and the tail |
| **Brief** | [`.claude/tasks/W111-the-one-fact-shapes-rewritten-as-patterns.md`](../tasks/W111-the-one-fact-shapes-rewritten-as-patterns.md), with [`.claude/handoff/W111.md`](../handoff/W111.md) on `task-W111` |
| **Model** | **Opus 5.5** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** Continues `task-W111` in `wt-W111`; stages 1 and 2 are merged (`main` `bf9004867`). |

**Why this model.** Opus 5.5: what is left is the design-heavy residue. The four readers (`boss_rules` 670 lines, `justice` 666, `anvil_unlocks` 646, `minigames` 612) are rule runners and boards whose records come from running or laying out the game's code. Each needs the library piece that carries its logic chosen, sometimes built (the maintainer's `Atoms` hole for `justice`), and proven byte-identical across three builds. The tail (copied helpers, docstrings, two slots, the byte windows) is mechanical next to that.

**Why this effort.** `high`: every conversion is proven identical on 1.24, 1.22 and 1.00, and a stricter pattern regularly breaks a test cut that has to be read against the game's code. L: earlier readers took 25-40 tool calls each and these are the largest four. **One worker, no subagents**: the maintainer's usage does not allow fanning out.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W111 (stage 3) — The last four readers as patterns, and the tail
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W111-the-one-fact-shapes-rewritten-as-patterns.md
HANDOFF: C:\Users\AJZul\Desktop\IdleonWork\wt-W111\.claude\handoff\W111.md (on branch task-W111; its last section is stage 3's measured list)
LOGS SO FAR: C:\Users\AJZul\Desktop\IdleonWork\wt-W111\.claude\logs\W111.md

0. WHERE YOU ARE. Stages 1 and 2 are merged: facts are typed without `Any`
   and sit in their places (`facts/<area>/<system>/`, each `Fact(place=...)`).
   **Continue `task-W111` in C:\Users\AJZul\Desktop\IdleonWork\wt-W111; do
   not branch again.**
   - `git -C C:\Users\AJZul\Desktop\IdleonWork\wt-W111 branch --show-current`
     must say `task-W111`; merge `main` into it before any code.
   - Read the handoff's last section whole, then the brief's bullets on
     helpers, docs, slots, windows and sizes, then
     `context/decisions/declarative-facts.md` and
     `context/decisions/facts-in-their-places.md`.
   - Read `CLAUDE.md`, `.claude/rules/facts.md`, `docs/fact_library.md`,
     `.claude/logs/README.md`, `standards/merge_review.md`.
   - Read the shapes before writing any new one: `facts/shapes/values.py`
     (narrowing a read value), `inside.py`, `ladder.py`, `payouts.py`,
     `grants.py`, `chances.py`, `sites.py`, `cycled.py`; and declared facts as
     worked examples (`facts/npcs/dialogue.py`,
     `facts/world_5/the_caverns/monuments/monument_reward_waves.py`).

1. THE RULINGS ARE MADE: the brief's, the handoff's (`justice` reads through a
   generic `Atoms` hole: each atom kind a pattern with holes, `&&` as `all`, a
   negated guard as `not` or a flipped `held`, the rest kept as `code`, written
   with the letter names the screen reads), and the two decisions files. Ask
   only what the code cannot answer, each option on real rows from the game,
   with the one you would choose and why.

2. THE WORK, in this order, one reader proven and committed before the next:
   a. The four readers: `facts/enemies/bosses/boss_rules_reader.py`,
      `facts/world_5/the_caverns/monuments/justice_reader.py`,
      `facts/world_1/anvil/anvil_unlocks_reader.py`,
      `facts/events/minigames_reader.py`. Each fact reads patterns and holes;
      the `<name>_reader.py` goes; its row leaves `tests/test_file_sizes.py`;
      `hand_readers` in `idleonwikibot/core/tools/checks/ratchets.toml` drops
      by one. **A rule may not be run with hand-fed bindings** (the guard
      refuses `bindings=` outside `core/logic/run_rule.py`): a formula the
      fact must evaluate is a hole evaluating the canonical tree (as `Peaks`
      in `monument_reward_waves`), or a rules fact run by the repository
      through `GameRule.at`. A piece two facts could use goes into
      `facts/shapes/`, generic, its docstring saying what code shape it
      reads.
   b. The byte windows of those readers go with them, placed by the enclosing
      function, branch or statement; one that must stay is a Hardcoded log
      line saying why.
   c. The tail: the nine `<name>_reader.py` shapes that take their fact's
      values (`boxes`, `event_state`, `purchases`, `rerolls`,
      `royal_screens`, `signs`, `spawns`, `talent_bonus`, `vault`) and
      `facts/shapes/one/table_rules.py` lose their copied helpers (one shared
      form each, in the shapes library) and their copied docstrings (the fact
      file says what the game does, the shape what code it reads);
      `PITY = 344` and `EVENT_POINTS = 310` are read from the code that names
      them, or kept with a per-build check and a Hardcoded line;
      `python -m idleonwikibot library` regenerates the catalogues.

3. THE PROOF:
   - Baseline: `main`'s facts-only on the archived 1.24, 1.22 and 1.00 into a
     scratch sections root (seed each `<root>/<version>/` with a copy of
     `main`'s `generated/sections/<version>/_customblocks.json` first:
     facts-only refuses an empty root). Run it once, at the start.
   - Per reader: the fact read pointed at its `at`
     (`core.extract.facts.pointed`) inside
     `core.extract.facts.remembering()`, its JSON compared with the
     baseline's, keys in order, on the three builds.
   - Per batch: a full `extract --facts-only --version <v> --workers 3` from
     `wt-W111` (`PYTHONPATH=.`) into a seeded scratch root, all three builds,
     compared entry by entry with the baseline: identical.
   - A change to a shared shape is a change to every fact: run the batch
     proof before committing it.

4. EXECUTE to `.claude/standards/coding_style.md`.
   - Interpreter: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.venv\Scripts\python.exe
   - The commit hook runs the guard suite; never `--no-verify`. No `Any`,
     `cast`, `object` for a type, `# type: ignore`; per-file counts in
     `tests/banned_pattern_cases.toml` and the ratchets only fall.
   - **Commit whenever a reader is proven**, staging its files by name.
   - **Files that are not yours: leave them exactly alone.**

5. NO WIKI WRITES in this task.

6. VERIFY: `python -m idleonwikibot check` (ruff, mypy, the guards and the
   tests the change reaches; it chunks large file lists). Never run the whole
   suite; run tests in the background and go on; wait only for the last run.
   A test your change breaks is yours to update. In this worktree, failing as
   on `main` or for its missing `generated/`: `test_friend_bonuses`,
   `test_wiki_account_upgrades` (2), `test_move_places` (six repository
   moves `main` plans), `test_wiki_glyphs`, `test_wiki_worlds`,
   `test_a_run_says_what_it_has` (2), `test_cli`'s written-proposal test,
   `test_declared_subjects[Tournament]`.

7. FINISH. Only if step 6 passed.
   - **`git branch --show-current` must say `task-W111`.**
   - `.claude/logs/W111.md` (both headings) and the handoff, closed.
   - `.claude/changes/W111.md` gains what stage 3 changed for a reader; it
     names no task, decision or Claude.
   - **Never edit `RELEASES.md` or `MASTER_STATE.md`.** Merge `main` into
     your branch whenever it moves; **never merge your branch into `main`**;
     **never push.**
   - The ready message to the wiki agent, as `standards/merge_review.md`
     gives it.

ONE WORKER. **No subagents, no workflows, no parallel sessions**, for any
part of this task, whatever the size of a piece: the maintainer's usage does
not allow it. Do the work in this session.

LEAN. Fewest tool calls (batch reads and checks into one script), read only
the span you need, no unrequested extras, short reports.

SCOPE. The brief is the whole task. A request beyond it is restated and
confirmed with the maintainer, then filed by the architect, not built here.

TURNS. Wanted stops: a question the code cannot answer, and a blocker only
the maintainer can clear. A message with no tool call ends your work; put
status in the same message as your next tool call.

REPORT, and everything else you write: **formal, not narrative.** What was
done, what was not done, what was measured. No first person.
```
