# Task W63 — The Luminous Menagerie page: Missions, Unlocks and Boosts

**Model:** Opus · **Size:** M · **Touches:** new repositories and code facts for the Menagerie, a new subject and `Module:<Subject>`, its data page, the Menagerie article (and links from World 7 pages)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **This task builds its own repositories and code facts** (no Menagerie repository exists yet; the 1.23 logic `MenagerieStuff`, 50 rules, is new); a new fact is a shape (the guide). **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer asked (2026-10-17)

Build 1.23 adds the **Luminous Menagerie** (patch notes: `.claude/context/patch-notes-1.23.md` note 1; the check: `patch-notes-1.23-check.md`). Its screen (`.claude/context/menagerie-1.23.png`) has three columns, and the page has **one section for each, named as the game names them**:

1. **Missions**: every mission listed, one line each (its requirement, the rank it opens at, its reward); a table, not cards, where cards would crowd.
2. **Unlocks**: one-time purchases (25): cards, each with its picture, its category (Sailing, Spelunk, Divinity, Jelly, Musselini, …), what it unlocks and its Lumi cost.
3. **Boosts**: upgradable bonuses (25) with levels: cards with a level calculator (the bonus and the Lumi cost at a level), each bonus in the bonus lists where it boosts a stat.

Also on the page: Lumi (how it is gained, the gains rate's sources: the Magni Pufferfin card, the Dancing Coral, the Chlorine atom…), and Menagerie Rank (what it opens), all from the game's code.

## How it runs

1. **Read-only, a stop**: where the game holds missions, unlocks and boosts (sections, `MenagerieStuff` rules, code lines), their fields on real rows, and the page layout drafted.
2. **Repositories and facts**, with tests.
3. **Sandbox, change list, the maintainer's go**: data page, module, article.

## Acceptance

Every mission, unlock and boost from the game's data; the three sections as named; calculators match the game at a few levels checked by hand from the formula; no error at 375 px or desktop. **CHECK, DON'T RECALL.**
