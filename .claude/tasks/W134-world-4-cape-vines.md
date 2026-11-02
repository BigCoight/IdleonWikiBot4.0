# Task W134 — World 4's cape vines: a repository and a page table

**Model:** Opus · **Effort:** `medium` · **Size:** M — a new system read from 1.25's code: find it, model it, export it, draw one table.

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
