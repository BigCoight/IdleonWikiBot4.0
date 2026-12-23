# Task W31: skull bonuses, card set tiers, and the skills an EXP bonus reaches

**Model:** Opus · **Effort:** `medium` · **Size:** M. Three small additions; the reasoning is in tracing which skills two EXP multipliers reach, and why the card tiers come out too high.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub [#14](https://github.com/BigCoight/IdleonWikiBot4.0/issues/14), three of the four boxes added 2026-12-23 (the other, The Slab on the changelog, ships with W30).

## The work

1. **Celestial Skulls** (The_Rift#Celestial_Skulls): "list the 3 bonus types given by having certain numbers of Celestial Skulls and also include this information in the calculator output."
   - Read from the code which bonuses the skulls give, the skulls each starts at, how each grows, any cap. The box says three; report it if the code differs.
   - One repository row for each bonus; a table on the page; the calculator shows what each gives at the skulls typed. Today's reader is `facts/world_4/rift/celestial_skull_rules.py`, the repositories `repos/world_4/rift/celestial_skull_repos.py`, the page `subjects/world_4/rift/the_rift.py`.
2. **Extreme Resources card set** (Cards#Extreme_Resources): the listed star tier requirements are too high; the box suspects card slots nobody can obtain are counted.
   - Find what the game counts and against what. Show the tiers for the cards that can be obtained now, by a rule, not a typed number, and check every other card set for the same fault.
   - Say which cards were counted and why each cannot be obtained.
3. **Skills reached.** For the Extreme Resources set's Skill EXP multiplier, and for the Legend Talent `Skillium Fancyson`: every skill the code applies it to, and every one it does not.
   - One shared way to list them, read from the skill EXP formulas (`core/bonuses/`), used for both. A note below the set, naming whichever list is shorter; on the talent's row only if its description claims otherwise.
   - A mismatch between text and code is told to L4. The Prehistoric Set (2x in all World 7 skills, half in Research) is a known case: check the method against it.

## Rules

- Values come from the game's rules, never typed. Build from the live page and live module.
- W26 is working in `core/bonuses/caps.py`, `views/bonus_caps.py`, `core/wiki/upgrade_caps.py` and `Module:Bonuses`; L4 in `core/bonuses/text_effect.py`. Read them, do not edit them.
- Nothing is written to the wiki without a go: sandbox at 375 px and desktop, change list, then the ask.

## Done when

- The touched tests, `ruff` and `mypy` pass; the calculator is checked against the rules at several skull counts, each threshold included; the card tiers are checked against the figures the box disputes; the work is on its own branch, READY for the master.
