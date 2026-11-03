# Task W136 — Account, all systems, plumbing and the card pack: subjects rebuilt on the machinery

**Model:** Opus · **Effort:** medium · **Size:** L — the pilots set the pattern; each subject still needs judgment on which repositories, facts and pending reads it wants.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Branch (overrides WORKER.md)

From `task-W115b`, not `main`:

```
git -C C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0 worktree add -b task-W136 ../wt-W136 task-W115b
```

Merge `task-W115b` into your branch whenever it moves; never `main`, and never your branch into `task-W115b` (it is merged back for you after review).

## Scope

Step 3 of W115 for account, all systems, plumbing and the card pack: `subjects/account/**`, `subjects/all_systems/**` (Bonuses excepted: it is a signed-off pilot), `subjects/plumbing/**`, `subjects/card_pack.py`. About ~85 list entries today. Six other sessions rebuild the other areas at the same time (W137, W138, W139, W140, W141, W142); touch no subject outside your scope. A repository, model or library piece another area may also want is built shared, once, and named in your log's **Likely needed elsewhere**.

## Read first

- `.claude/tasks/W115-subjects-rebuilt-on-the-machinery.md` (the goal, what may not happen, the "done" test) and, on `task-W115b`, `.claude/handoff/W115b.md` (its top sections: what the pilots settled).
- The three signed-off pilots as the pattern: `subjects/world_2/arcade.py`, `subjects/world_5/caverns.py`, `subjects/all_systems/bonuses.py`, and the repositories and models they read.
- `docs/declarations.md` (which declaration for which data: one `Rule` with a `Mode`, `Section` and its options, `Combined`/`Join`, `Table`/`Keyed`/`Values`/`Shown`, `Sampled`, `SteppedRepo.bought_while`), `docs/sections.md`, `docs/library.md`.

## The work

Per subject, one commit each: game data through repositories (declared sections, rules run by the rule environment, typed `Combined` rows), the subject only declarations over them. Done for a subject when its subject file and every repository and model it reads are on **no** list (banned cases, subject shape, shortcuts, `Any`, Pylance, `hand_rules`, size), and `output-compare --subject <Name> --facts` gives byte-identical data pages (keep keys with `names={...}` on the `Table`). Each subject's test runs on a cut fixture, never `generated/`.

- A value the game holds is read from it (a shape, a rules fact, a rule run); one no fact reads yet is `pending(..., why="fact: ...")`, and `pending_constants` may not rise across your branch.
- Display scalings of percents go through `Percent` (`to_fraction`, `of_fraction`, `to_factor`).
- The list files (`tests/*_cases.toml`, `core/tools/checks/ratchets.toml`, `tests/test_file_sizes.py`) are shared with six other branches: remove or lower only your files' rows, keep each edit to its own lines, and never reorder or reformat a list.
- Main's `generated/` builds hold stale `arcade_bonus_rule`, `arcade_cost_rule`, `buff_cavern_rules`, `rule_calls` and `stat_formulas` records until the pilots merge; they reach only the pilots, not your subjects.

## Done when

Every subject in scope meets the "done" test, every list has fallen by what was rebuilt, `.claude/logs/W136.md` and `.claude/changes/W136.md` are written, and the READY message goes to the wiki agent. No wiki writes and no sandbox pass: those wait for the maintainer's go after the merge.
