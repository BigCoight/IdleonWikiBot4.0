# Task W17 — Explain Forge Cards and Spelunking's Auto mode from the game code, and fix Summoning's [Expand] toggle

**Model:** Opus · **Size:** M · **Touches:** the Forging and Spelunking articles (one-off edits), `wiki/Module_Summoning.lua` or the site CSS it relies on, code facts where a value is traced

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** An
article is changed only as a one-off edit, never adopted by the bot.

## What the maintainer asked, as given

> On Forging page (https://idleon.wiki/wiki/Forging#Forge_Cards), in the Forge
> Cards section, the wiki incorrectly claims that the last two tabs of the Forge
> do not drop cards, but they in fact do. Can Claude please explain what the
> requirements or chances are for the cards to drop in each of the four tabs of
> the Forge and include that info in this section of the wiki.
>
> Add a section to the Spelunking page about the Auto button mode using game
> code but translated into a human readable way. Explain what the speed of each
> tier of the Auto button mode is, and also explain the game logic in how
> Elixirs are used during Auto mode.
>
> Why is the [Expand] toggle cut off half way in the display on summoning page
> tables

## What there is, measured 2026-09-30 on the live wiki

- **Forging, "Forge Cards"**: three sentences. The first tab (four slots) drops
  Fire Forge Cards and the second Cinder Forge Cards; "The last two tabs do not
  drop cards." Two `{{Sources/datarow}}` calls follow.
- **Spelunking**: 6,665 bytes; sections from "Getting started" to "Skill
  Mastery", with "Elixirs" and "Shop". No section on the Auto button.
- **Summoning**: 6,360 bytes of `#invoke:Summoning` calls (`battles` 8 times,
  `upgrades`), plus `Summoning_Endless_Table`. The collapsible tables are drawn
  by `Module:Summoning` (W6); W6 also stopped captions wrapping (`4e3e53d`).

## How it runs

1. **Read-only: the three findings.** Each shown with the game code that
   proves it (function, branch, offset) and a real value checked against the
   game:
   - the card drop per forge tab: the chance or requirement for each of the
     four tabs, and what changes it;
   - the Auto button: its tiers, the speed of each, what unlocks them, and how
     Elixirs are spent while it runs;
   - the [Expand] toggle: the cause, shown in a render.

   **This is a stop.**
2. **The edits, each with the maintainer's go**: the Forge Cards section
   rewritten, a new Spelunking section, and the toggle fixed where its cause is
   (the module or the CSS). Built on the live page, revision-guarded, rendered
   with `action=parse` first.

## Open questions

1. **Where the values live**: written into the article as text, or drawn from a
   code fact through a module so a patch updates them?
2. **The toggle's fix**: if the cause is the site CSS (`MediaWiki:Common.css`),
   which the bot does not edit, is the change handed to the maintainer?

## Acceptance

- Every number on the two sections traced to the game code, with the offset in
  the report.
- The Forge Cards section states all four tabs.
- The Summoning tables' [Expand] toggle shows whole, checked in a render.
