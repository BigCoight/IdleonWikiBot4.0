# Task W22 — Draw Killroy's Slaughterhouse from game data

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/subjects/`, `wiki/`, the Killroy's Slaughterhouse article

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**
**Waits on Task 14** ([`14-killroy-repositories-for-the-skull-shop-and-room-upgrades.md`](14-killroy-repositories-for-the-skull-shop-and-room-upgrades.md)),
which builds the repositories this page reads, except Killroy Prime.

## What and why

The maintainer wants every table on
[Killroy's Slaughterhouse](https://idleon.wiki/wiki/Killroy%27s_Slaughterhouse)
drawn from game data and shown through modules (2026-10-02, relayed by the
Master Architect). Task 14 builds the repositories; this task draws the page.

## What there is, measured 2026-10-02

| Table | Rows | Repository |
| --- | ---: | --- |
| Skull Shop | 20 | `SkullShopItemRepo`, extended by Task 14: unlock tier, reward item, the formula from `KillroyBonuses`, its cap and save slot, and every reader of the value |
| Room Upgrades | 6 | new in Task 14, traced from code |
| Killroy Prime | 350 | `KillroyPrimeRepo`, run from the game's `KillroyDMG` rule; **ready now** |

- **The page is wrong in two ways, to be corrected by the conversion:**
  - every upgrade from row 11 on diminishes as `L/(k+L)`; the page's
    "+0.01x per level" figures are not the game's;
  - **rows 16 and 17 are a game bug the page states**: the shop shows them as
    multipliers (1.44x), but the game applies `1 + v/100` (×1.0144). Row 17
    reaches only Research EXP and Spelunking EXP. Write-up:
    `C:\Users\AJZul\Desktop\IdleonWork\killroy-skull-shop-multiplier-bug.md`.
- Task 14 lists every page claim the code contradicts in
  `.claude/context/state/killroy.md`.
- **W16** covers the other hand-written tables and leaves this page to W22.

## How it runs

1. **Read-only: the page against Task 14's repositories and
   `killroy.md`**, every claim the code contradicts, and the design: the Skull
   Shop (shown value, applied value, the bug), the room upgrades, Killroy
   Prime. **A stop**, with the questions.
2. **The data page and module**, on the sandbox beside the live page.
3. **The article, with the maintainer's go**: every wiki-only fact carried
   word for word.

## Open questions

1. **The bug**: rows 16 and 17 shown with both values (the shop's and the
   game's), and a note naming the bug?
2. **Killroy Prime now**: drawn ahead of Task 14, or with the rest?

## Acceptance

- Each table drawn from data by a module call; Killroy Prime's 350 rows from
  `KillroyPrimeRepo`.
- Every value the code contradicts is corrected, and rows 16 and 17 state the
  bug.
- No render shows an error, `<BAD NUMBER>` or `1 in INF`.
