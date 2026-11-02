# Task W134 — New game data on the wiki: cape vines, dungeon multipliers, Pet Mart gems

**Model:** Opus · **Effort:** `medium` · **Size:** L

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## What and why

1.25 added a cape vine feature in World 4 (the maintainer, 2026-11-02). No repository reads it. The build's pictures name it: `assets/data/CapeVineBG.png`, `CapeVineDeposit.png`, `CapeVineHighlight.png`, `CapeVineInfo.png`, `CapeVineRope0.png`, `CapeVineRope1.png` (the 1.25 changelog, `generated/exported/1.25/changelog.md`), beside the new cape `EquipmentCape23` (Lovely Balloon) and `CapeHelpA/B`.

## The work

1. Find the feature in 1.25's code (`CapeVine`, the cape help screens, what a deposit costs and grants, where its levels or unlocks are saved). Record what each value is, with its section or code site; an unlabelled value goes to the developer list.
2. A model and a repository for it, values read from the game (a code fact through a shape where it lives in code), with its tests on a cut.
3. A subject and its table on the page the wiki gives the feature (ask the maintainer which page, or whether a new one, Title Case).
4. Any bonus it grants listed in the bonus index, if the index reads that kind of source.

## Acceptance

Values drawn from the game, no typed number without its check; sandbox pass with a change list before any live write; renders clean at 375 px and desktop. **CHECK, DON'T RECALL.**

## Merged in

This task also does these briefs' work; each is done when its own acceptance holds.

- **W135**, [Dungeon credit and flurbo multipliers as rules facts](parts/W135-dungeon-credit-and-flurbo-multipliers.md): its brief is part of this task, acceptance included.
- **W122**, [The Pet Mart's daily free gems, recorded and computed](parts/W122-pet-mart-daily-free-gems.md): its brief is part of this task, acceptance included.
