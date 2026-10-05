# Task W33 — Quest requirements and stamp texts say what the game does

**Model:** Opus · **Size:** S · **Touches:** `core/wiki/npc.py` (quest requirement text), the stamp data a stamp's calculator reads (`Template:ItemStampBonus` and what fills its `text`), the NPC and stamp data pages

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## Source

GitHub issue #3 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 2)",
filed by tomxc, the two items added 2026-10-05. Quoted as given.

## What was asked

1. > For all Quest requirements column text displays, it's inaccurate to
   > display a greater than sign when the actual conditions are greater than or
   > equal to [...] In all applicable situations, change > to ≥ when it's
   > accurate to do so. For example if the requirement is to get 99999 kills,
   > then change the Requirements column text from `> 99999` to `≥ 99999`
2. > **Bug:** On Gold Ball Stamp (https://idleon.wiki/wiki/Gold_Ball_Stamp),
   > the calculator's bonus text incorrectly states `% HP Food Effect` instead
   > of the real bonus of `+% reduced golden ball cost for upgrades`. Audit all
   > other stamp calculators to see if they're listing the correct bonus text
   > or not.

## What there is, measured 2026-10-05

- **Quests**: `core/wiki/npc.py` line 126 writes every custom requirement as
  `f"{one.description} > {one.target}"`, whatever comparison the game makes.
- **Stamps**: `SpecificItemRepo` gives each of the 128 stamps two texts: the
  item's `bonus` (`+{% reduced golden ball cost for upgrades`) and
  `stampData.upgradeText` (`{}% HP Food Effect`). `Template:ItemStampBonus`
  shows `upgradeText`. The two differ on 83 stamps; most are wording ("Base
  Move Speed" against "Movement Speed"), but some name a different stat:
  Gold Ball Stamp (HP Food against golden ball cost) and Hermes Stamp (STR
  against AGI). `stampData.effect` (`GoldBallz`) is the key the game's
  formulas read.

## What it builds

1. **Quest requirements** carry the game's comparison: each requirement kind's
   check read from the game's code, and `≥`, `>` or `=` written to match. A
   kind whose check cannot be found is named in the report.
2. **Stamp texts**: for each of the 128 stamps, which text the game shows
   where, and which one names what its `effect` key really feeds (from the
   formulas that read it). The calculator shows the true one; every stamp
   whose two texts name different stats is listed with the game's evidence,
   and goes to `reports/questions-for-the-developer.md` where the game's own
   texts contradict each other.

## How it runs

1. **Read-only, a stop**: the quest checks by kind, with their code lines; the
   128 stamps sorted into same meaning, wording only, and different stat, each
   different-stat row with the formula that reads its effect key.
2. **The fix**, republished with the maintainer's go through `wiki-update`.

## Coordination

Runs beside W30, W31 and W32. **W32 owns `StatBonusRepo` and `core/bonuses/`**:
which stat a stamp's effect key feeds is W32's mapping, so ask W32 for it
rather than building a second one. Messages copy the wiki agent; the dispatch
prompt's COORDINATION section is the rule.

## Acceptance

- No quest requirement shows `>` where the game checks `≥`.
- Every stamp's calculator names what its effect feeds; the different-stat
  stamps are listed with evidence.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
