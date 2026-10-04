# Task W29 — Draw the game's font icons in place of their characters

**Model:** Opus · **Size:** M · **Touches:** a code fact or repository for the font glyphs, the icon files (uploaded), `wiki/Module_GameTable.lua` (the text helper), the subject modules whose text carries the characters

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first** (its
Files section: wiki names first, SHA-1 dedupe, no overwrite without a go).

## What the maintainer asked, as given

> Can we have another task to replace the chinese symbols with the in game
> icons? `When you generate fuel while at max capacity, you get +1 识` so that
> `识` needs to be that particular fire icon
>
> `Fireplaces can be changed to purple, which each give +1蒲/sec` `蒲` is that
> purple icon

Shown: Sushi Station's Overtuned Fuel (`+1` and a flame icon) and Potassium
Firelighter (`+1` and a purple icon) as the game draws them.

## What there is, measured 2026-10-04

- **The game draws icons as characters of its bitmap fonts.** The assets hold
  BMFont pairs, `assets/graphics/1x/font-<n>.fnt` with `font-<n>.png`
  (font-101, 106, 107, 108, 109, 137, 151, 152, …). A `.fnt` maps a character
  id (the code point: `识` is 35782) to a rectangle on its page picture. So
  every icon the text uses can be cut exactly as the game draws it.
- **In the bot's data pages: 15 characters, 51 uses**
  (`generated/exported/1.22/wiki/*-data.json`):

  | Character | Uses | Where | Example |
  | --- | ---: | --- | --- |
  | 梦 | 10 | Caverns | `Summoning Doublers 梦(TAP ME)` |
  | 貴 貯 | 6 each | Bubba | `extra Meat Slice production @ 貴貯 @` |
  | 由 申 | 6 each | Spelunking | `由[申由?-由申~[申` (likely a decoration, not an icon) |
  | 而 | 4 | Caverns | `chance for 2而 ribbon combine` |
  | 鉢 | 3 | Caverns | `but only get 鉢(Total Currency Mult` |
  | 千 | 2 | Classes | `{千@HIGHER BONUSES FROM` |
  | 膛 | 2 | Royal Armory | `Click the 膛 button to see Purif…` |
  | 访 尬 | 1 each | Caverns | `BELL RING\|访 PING RATE` |
  | 潤 | 1 | Coral Reef | `+{% Minehead DMG潤Money` |
  | 狙 | 1 | Jelly Operator | `Each 狙 multiplies all DMG` |
  | 识 蒲 | 1 each | Sushi Station | the maintainer's two examples |
- **In hand-written article text**: only `由`/`申` (6 uses) on Strange Gold
  Piece.
- Some characters may be layout, not icons (`@` already means a line break;
  `由[申…` reads as a frame drawn from glyphs). Part 1 tells them apart.

## What it builds

1. **The glyph map**: every non-Latin character id in the game's fonts that a
   text uses, with its font, rectangle and the picture it draws, as a code
   fact or repository (named by Task 8's rule). Re-read each build, so a new
   icon is picked up.
2. **The icon files**: each glyph cut from its font page and uploaded under a
   wiki name (existing files reused, found by SHA-1; no overwrite without a
   go).
3. **The text helper**: `Module:GameTable`'s text function (and any module that
   writes game text) replaces each icon character with its picture, inline at
   the text's height, with the character's meaning as alt text. A layout
   character is dropped or drawn as the game lays it out, as Part 1 decides.
4. **Every use replaced**: the 51 in the data pages, and Strange Gold Piece.

## How it runs

1. **Read-only, a stop**: each of the 15 characters located in the fonts,
   cut, and shown beside the game's screen text; icon or layout; and the wiki
   files it matches. With the questions.
2. **The map, the files and the helper**, on the sandbox, at 375 px and
   desktop.
3. **Published with the maintainer's go**: uploads, then the module, then a
   purge and a scan that finds no CJK character left in any bot table.

## Open questions

1. **Repositories**: may this task build the glyph map itself (as W6, W13,
   W15, W22 and W24 may), or does it go to the Master Architect?
2. **Layout glyphs** (`由[申…`): drawn as the game draws them, or dropped?
3. **Icon size**: the text's height (inline), or a fixed 16 px?

## Acceptance

- No bot table or item page shows a CJK character, checked by a scan.
- Each icon is the game's own glyph, matched to its character by the font's
  map.
- A new build's new icon is picked up without hand work.
