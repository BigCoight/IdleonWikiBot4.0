# Task W21 — Table the Spelunking Lore Journal bonuses

**Model:** Opus · **Size:** S · **Touches:** the Spelunking article (a one-off edit or a module call), `core/wiki/subjects/`, a code fact if the chances are in code

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** W17
traced Spelunking's Auto mode the same way: [`context/decisions/forge_cards_and_auto_mode.md`](../context/decisions/forge_cards_and_auto_mode.md).

## What the maintainer asked, as given

> Add another table to Spelunking page describing the bonuses you get from
> reading Spelunking Pages (the bonuses that show up under Lore Journal).
> Display the minimum required page and chances to unlock each bonus for each
> Chapter from 1 through 6.
> Example: 12.5% chance to unlock the fourth bonus type from Chapter 4 pages,
> with a minimum requirement of (number) pages per stack read.

## What there is, measured 2026-10-02

- **The Spelunking article**, section "Lore Journal": two sentences. Chapter
  bonuses are earned by using Spelunky Pages from Cave Nodes; nothing says what
  they are or how they unlock. "Cave Nodes" lists the six chapters' nodes
  (Chapter One 'The Fear Within' to Chapter Six 'Kelp Primeval'), and five
  batches of pages may be read a day by default.
- **The bot**: no repository is named for the lore bonuses.
  `SpelunkingTunnelRepo` and `TomeEpilogueBonusRepo` mention lore; neither is
  known to hold the chapter bonuses.

## How it runs

1. **Read-only: the finding.** For each chapter 1 to 6: its bonus types, the
   chance to unlock each, the minimum pages per stack read, and what changes
   them; traced to the code that reads a stack (function, branch, offset) and
   checked against a value from the game. **This is a stop.**
2. **The table, with the maintainer's go**: under "Lore Journal", one row per
   chapter and bonus, chances through `{{Chancedisplay}}`, page counts through
   `{{Numdisplay}}`, drawn from data where the values are the game's.

## Open questions

1. **Data or text**: drawn from a code fact through a module, so a patch
   updates it, or written into the article?
2. **Repositories and code facts**: may this task add the code fact it needs,
   or does it go to the Master Architect?

## Acceptance

- Every chance and page count traced to the game's code, with the offset in the
  report.
- The table covers chapters 1 to 6 and every bonus type in them.
- It renders at 375px and desktop with no error.
