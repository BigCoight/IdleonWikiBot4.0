# Task L4: find where the game's text and its code disagree

**Model:** Opus · **Effort:** `high` · **Size:** L. Follows W26, whose bonus groups and caps it reads.
- Building the evidence for each text and proving the method on known bugs is the reasoning; the reading itself is many small judgements made by agents.

**Read [`.claude/WORKER.md`](../WORKER.md) first.**

## Why

The maintainer (2026-12-22) wants an automated way to find bonuses that do not do what the game says. `core/bonuses/text_effect.py` judges a few known faults over the bonus flow; everything else on issue [#2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2) was noticed by a player.

## The work

1. **Known answers.** From issue #2 and `context/state/issue-2-part-6.md`, list each settled bug as: text, code, fault, and whether text against code could show it. Crashes, timing, map and drawing bugs are marked out of reach. Hold back a third as the test set; the agents never see the list.
   Two more found with W26's caps, not yet on issue #2: Killroy's shop "5% Chance for +1 Grade for your Gallery in World 7!", of which the code counts at most 2 (`KillroySkullShop` 15); and the Prehistoric Set, whose text says 2x EXP in all World 7 skills while Research counts at most 50% of it.
2. **Checks from known shapes**, beside the ones in `text_effect.py`: an upgrade that reads another's index or slot; a bonus nothing reads; a text naming a group ("all resources", "all skills") whose code leaves members out; an additive term described as a multiplier; a step that pays every 100 levels where the text says 10; a shown value that passes a hidden cap, the most common fault of all (GIFTS ABOUND shows +39%, the code stops at 35%; caps from W26); a chance that reaches its effect only through `floor(1 + chance)` with no random number (Parchment Doubleprint, Armory upgrade 39: nothing until level 100; [`issue-2-part-7.md`](../context/state/issue-2-part-7.md)). Each runs on a new build as part of the update checklist.
3. **One page of evidence a bonus**: its text as shown, its values, every place the code reads it with the code around it, the stats it reaches and how it stacks. Built from repositories and facts for all of `BonusEntryRepo` (about 6,100); a bonus with no evidence is listed, never judged.
4. **The pilot.** One area, plus the test set mixed in unmarked. Agents mark each bonus agrees, disagrees or unsure, quoting the code. A second agent, given only the claim and the evidence, tries to disprove each disagreement. Report how many known bugs were found, how many findings were false, and what a full run would cost.
   **Stop here and show the maintainer.**
5. **The full run**, on the maintainer's word: every bonus by area, then what the menus show where the code that draws them can be read.
6. **What comes out**: a list by system with text, code, effect in plain numbers and confidence. The maintainer picks what goes to issue #2 and which pages get a note. A judged row is kept as `overrides/names/text_effect.toml` keeps them, so the next build only re-reads bonuses whose text or code changed.

## Rules

- A finding quotes its code. "Unsure" is a good answer; a guess is not.
- A disagreement caused by our own reading of the code is a fault to fix here, and is counted apart.
- Nothing is posted or written to the wiki without a go.

## Done when

The pilot's figures are shown and accepted, the full run's list is with the maintainer, and the checks run on every new build with tests on cuts.
