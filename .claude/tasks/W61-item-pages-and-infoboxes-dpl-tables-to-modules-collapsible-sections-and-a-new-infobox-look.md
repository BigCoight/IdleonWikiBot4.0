# Task W61 — Item pages and infoboxes: DPL tables to modules, collapsible sections, and a new infobox look

**Model:** Sonnet 5.5 · **Size:** L · **Touches:** `Template:Producible/*`, `Template:ProductionSlot`, the DPL templates, `Template:Usedin/*`, `Template:ItemSources`, `Template:ItemRecipe` and the item totals, `Template:ItemInfobox*` and their styles, the tabber styling, `Module:GameTable` (section box reuse)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer asked (2026-10-16)

1. **Old DPL tables become modules.** For example Smithing's "Production Items": `{{Producible/head}}` plus `#dpl` over `Category:Producible` and `{{ProductionSlot}}/row`. DPL is also in `Template:InfoItem`, `Template:Boss`, `Template:InfoEnemy` and `Template:ItemInfoboxLayout` (four user sandboxes too, left alone). Each becomes a subject table drawn from bot data (a repository first; data gaps go to the Master Architect), or is removed where nothing calls it.
2. **`Template:Usedin/datarow` and the `Usedin` family's data rows go**: `Module:ItemUsedIn` replaced them. Every caller listed first; removed only with no reader left.
3. **Item pages' sections fold like the rest of the wiki**: Sources, Recipe and Totals in the section box every GameTable now uses (full-width head, ▾/▸). Recipe and Totals sit in a tabber today, which cannot fold: restyle the tabber, or replace it, so a section both folds and holds tabs.
4. **A sitewide option to turn tabs off** (the maintainer, 2026-10-16): a reader's setting, or one switch for the whole wiki, that draws every tabber's tabs as plain sections one under another. Ask which in the round.
5. **A proposed new infobox look** in line with the section boxes and cards: drafted on the sandbox at 375 px and desktop, shown beside today's before any change.

## How it runs

1. **Read-only, a stop**: every DPL use and its callers; every `Usedin` caller; the tabber options (restyle against replace) on a real item page; the infobox draft. Then the question round.
2. **Build**, piece by piece, with tests where Python changes.
3. **Sandbox, change list, the maintainer's go per piece** (these reach every item page).

## Acceptance

No DPL left outside user sandboxes; no `Usedin` data row with no reader left; item page sections fold with their tabs kept; the infobox look agreed and live; no error at 375 px or desktop. **CHECK, DON'T RECALL.**
