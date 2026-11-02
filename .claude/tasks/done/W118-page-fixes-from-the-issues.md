# Task W118 — Page fixes from the issues

**Model:** Sonnet 5.5 · **Effort:** medium · **Size:** L — ten independent page fixes on existing modules and repositories, each small and well specified.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Issue #9 (To-Do Part 7). Read each item on GitHub (`gh issue view 9 --repo BigCoight/IdleonWikiBot4.0`) before starting it.

## The work

1. **The Gallery** (Important): Slot Sources and Slot Tier Sources as tables generated from the game's code.
2. **Event pages**: pet names in each event's Event Pet section link to `Pets`, not an enemy page.
3. **Tournament/Raids**: the loot changes table's title uses the difficulty's name ("Nightmare Raid Loot Changes"), not the raid's.
4. **Coral Kid**: the Transmute calculator's Time Elapsed diminishing returns checked against the code; each field's value shown beside the calculator (spirals for the divinity points, the active-kills and time multipliers).
5. **Construction#Tiny_Cogs**: the chance table and its "Start bonus" paragraph redone on 1.25 (the Menagerie unlock now counts).
6. **The Caverns/Sentinel Passages#Fountain**: the Water Upgrades' Cost Scaling value gets its label.
7. **Atom Collider**: every upgrade shows its Level 1 atom cost before a level is typed.
8. **Farming#Land_Rank_Database**: the fifth column's Legend Talent max counts the research upgrade that raises the talent's own max (+60, not +30), from the game's max-level rules.
9. **Luminous Menagerie#Silver_Jellyfish**: the MISC obol stats that qualify for its multiplier, from the code, without the unreleased Reach stat.
10. **Random Events**: each random event boss's base dungeon credits and flurbos.
11. **Atom Collider heading** (W117's answer on #9): `subjects/world_3/atom_collider/atom_collider.py`, `atom_rows`, says "The atoms below open one at a time, in this order, one for each of: …". The game counts its six sources (`AtomsAvailableAtAll`) and opens atoms in index order, so it reads "Each of the following opens the next atom, in any order: …".
12. **Left Hand of Learning and Cooking EXP** (W117's answer on #9): talent 42's values are a list of nine slots (Mining to Worship), and Cooking reads a tenth that never exists, so the talent gives no Cooking EXP. `Module:Talent/data.json` lists Cooking EXP among its `feeds`. Read the list's length from the game (a code fact) so the feed is left out while the list is short; it returns by itself if a build lengthens the list. The bonus index is W115b's: if the change belongs there, write it up for W115b instead.

**W115b is rebuilding subjects in `../wt-W115b`** (Arcade, Caverns and Bonuses as pilots, then every subject). Merge `main` into your branch daily; where a fix needs a Caverns or Bonuses subject change, make the smallest change and say so in your report.

## Acceptance

Each fix drawn from the game (no typed value without its check), sandboxed with a change list before any live write, renders clean at 375 px and desktop. **CHECK, DON'T RECALL.**
