# Task W31: the bonuses Celestial Skulls give, on the page and in the calculator

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S. The skulls' tasks are read already; this adds what the skulls give.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub [#14](https://github.com/BigCoight/IdleonWikiBot4.0/issues/14): "On The_Rift#Celestial_Skulls, list the 3 bonus types given by having certain numbers of Celestial Skulls and also include this information in the calculator output."

## The work

1. Read from the game's code which bonuses the skulls give, the number of skulls each starts at, how each grows, and any cap. The box says three; report what the code says if it differs. The present reader is `facts/world_4/rift/celestial_skull_rules.py`, and the repositories are in `repos/world_4/rift/celestial_skull_repos.py`.
2. A repository with one row for each bonus: its name as the game words it, the skulls it needs, its rule.
3. On The Rift: a table of the bonuses under Celestial Skulls, and in the skull calculator what each bonus gives at the skulls typed. `subjects/world_4/rift/the_rift.py` holds the data; `Module:TheRift` draws it. Build from the live module and the live page.
4. Where another bonus table should list these (`Module:Bonuses`), say so; W26 is working there, so do not edit it.

## Rules

- The values come from the game's rules, never typed. Where a text and its effect differ, say so and tell L4.
- Nothing is written to the wiki without a go: sandbox at 375 px and desktop, change list, then the ask.

## Done when

- The touched tests, `ruff` and `mypy` pass; the calculator's figures are checked against the rules at several skull counts, each threshold included; the work is on its own branch, READY for the master.
