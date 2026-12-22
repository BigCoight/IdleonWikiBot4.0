# Task W26: every hidden cap in the game's bonus groups, noted where players see the bonus

**Model:** Opus · **Effort:** `high` · **Size:** L.
- The caps and the groups are both already read for part of the game; the reasoning is in joining them for every stat, and in deciding which bonuses can truly reach a cap.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub [#14 Claude To-Do List (Part 9)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/14), its last two boxes. The maintainer widened the first (2026-12-22): not only the systems the box lists, but **every bonus group in the game**, sums and multiplications alike; each one with a hard cap is noted in the bonus tables and on the individual upgrades.

## What exists

- `facts/plumbing/rules/upgrade_caps.py`: every `min`/`max` around five upgrade branches (Exotic Market, Palette, Minehead, Sushi, Jelly). Solved and worded by `views/upgrade_caps.py` and `core/wiki/upgrade_caps.py`; decisions in [`hidden_caps_w14.md`](../context/decisions/hidden_caps_w14.md), which still hold (plain words, shared caps name the other bonuses, a step is no cap).
- `core/bonuses/stacking.py`: how each term of a stat's formula stacks, with `cap` and `floor` as places; `core/bonuses/formulas.py` and `flow.py`: each stat's terms and the stats it is reached through.

- `facts/world_2/alchemy/alchemy_bubbles/bubble_caps.py`: a third reader, for Alchemy bubbles only (`tests/test_bubble_caps.py`).

**The most common case** (the maintainer, 2026-12-22): the value shown in the game passes a cap the player cannot see. The bubble GIFTS ABOUND reads "+39% chance to not use up Divinity points when offering a gift!" while the code stops at 35%. The bubble page already lists that cap; the same note is wanted wherever this happens.

## The work

1. **Find out why Bottomless Shakers was missed.** The issue says its chance is capped at 60%; W14 noted no such cap. Confirm the figure in the code, and say which of W14's readers missed or refused it and why. Every other refusal of W14's (9 of 34 on 1.25) is settled the same way: solved, or reported with its reason.
2. **Every group.** Walk each stat's formula and record every cap around a term or a group of terms: the cap, whether it bounds one bonus, a sum or a product, and every bonus inside it. Caps written another way than `min(` count too: a clamp in a condition, a capped level inside a formula (Blood Marrow's level 294), a loop bound. List the forms found before building the reader. The five-branch fact and the bubbles' one are folded into it; several caps readers do not stay side by side.
3. **Which get a note.** A cap the player's own description already states gets none. A cap no reachable amount meets gets none, and is counted in the report.
4. **Where it shows.** Both on the bonus tables (`Module:Bonuses`) and on the upgrade itself. Check every system the box names and say so for each, even where there is no cap: Gaming Palette, Sushi Station, Royal Armory, Jelly Operator, Minehead, Stamps, Alchemy Bubbles, Exotic Market, Spelunking Shop, Character Talents, Luminous Menagerie (unlocks, missions, boosts).
5. **The Menagerie question.** For the boost "x cheaper summoning upgrades per 50 upg LVs": from the cost rule and the boost's rule, is there a level where each 50 levels cost no more than the 50 before? Answer with the formula, the level or the reason there is none, and the most the boost can reach. Draft the reply for the issue; the master posts it.

## Rules

- The caps are published values from repositories; the wording is one shared place, not a copy per subject. No subject reads code.
- Every file touched stays or becomes clean of the held lists (`health`).
- **Show the maintainer first**: the full list of caps found, by system, with the note each would get. Stop for the pick before publishing.
- Nothing is written to the wiki without a go: sandbox at 375 px and desktop, change list, then the ask.

## Done when

- `health` is no higher; tests cover one cap of each form in a cut; the issue's list is answered system by system; the master has the reply for the Menagerie box.
