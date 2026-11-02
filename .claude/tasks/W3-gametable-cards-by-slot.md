# Task W3 — GameTable cards placed by slot, with a default view per table

**Model:** Opus · **Effort:** `high` · **Size:** L — card slots and labels in `Module:GameTable`, the gadget's default view, three pages moved, each sandboxed and sent with a go.

**Read [`.claude/WORKER.md`](../WORKER.md) first**, then `.claude/standards/wiki_editing.md`. **Lean**: fewest calls, batched scripts, short reports. **Build every wiki edit on the live page** (`Module:GameTable`, `Template:GameTable/styles.css`, `MediaWiki:Gadget-GameTableLayout.js`, and `wiki/` mirrors), revision-guarded.

## Why

A swappable GameTable list is one table that the GameTableLayout gadget shows as a table or as cards. The card look converts the table by CSS alone, and it guesses badly (Eleven, 2026-11-03, with screenshots):

- **Event Shop** (`Module:Events` `p.shop`, e.g. `Events/Anniversary/2026`): the dividers ("Obtaining all bonuses from regular shop unlocks Blackmarket") are raw rows written as one `|colspan=3` cell. `rawLines` only tags a `!` heading as `gt-group`, so each divider is drawn as a card. The fix (one plain cell across the table is a group heading too) was drafted and previewed in the browser; write it in `rawLines`.
- **Event Shop cards**: four narrow cards with the price as a chip beside the name, where they were two wide cards with the description, then "Price 30" at the bottom. Cards of different text lengths no longer line up.
- **Event Shop / item tables**: the small "Source" label before the event names is gone (a long cell's label is hidden in the card look).
- **Royal Armory**: chips with no words, a "Lv" chip and a bare "7.74 T", from columns whose head is an icon or blank.

The maintainer's ruling (2026-11-03): **keep the Table / Cards switch on every swappable table**, and make the card look placed by the module, not guessed.

## The work

1. **Slots.** A column in a layout may name its card slot: `card = 'head'` (picture, name), `'body'` (long text), `'fields'` (one labelled line each, label left, value right), `'foot'` (pinned to the card's bottom: `margin-top: auto`, so cards in a row line up). `Module:GameTable` writes the slot as the cell's class; the card look places cells by slot. A column with no slot keeps today's placement, so nothing else moves until it opts in.
2. **Labels.** A column may give `cardLabel` for the card look, used where its head is an icon or blank (Royal Armory: "Level", "Total cost"); every card field shows a label unless its slot is `head` or `body`. The table look's heads do not change.
3. **Default view per table.** `layout=cards` or `layout=table` in the invoke (or `view` in the module's layout) sets which look a table opens in; the reader's choice in the gadget still wins and is remembered. One copy of the rows in the HTML: no second drawing (pages near the include-size cap).
4. **Group rows.** One cell across the table, `!` or `|`, is a `gt-group` and spans the cards' grid.
5. **Move three pages onto slots**, each with its own sandbox pass and change list: the Event Shop (`Module:Events` `p.shop`, cards by default, Price in the foot, Source labelled where the event pages list sources), Royal Armory (labels for every chip), Spelunking. Desktop and 375 px for each, in table and card view.

## Acceptance

Eleven's four points fixed on the three pages in both looks; every card field labelled; cards in a row line up; no other GameTable page changes until it opts in (check a sample: Arcade, Caverns, an item page). Module and styles before the pages that use them, each with a go. **CHECK, DON'T RECALL.**
