# Item pages, tabs, DPL tables and the table calculator (W61, 2026-10-21)

Survey measured on the live wiki, 2026-10-21. Answers are the maintainer's.

## Measured

- `#dpl` / `<dpl>` on 11 pages: Smithing (1), Template:InfoItem (3, on 31
  articles), Template:Boss (12), Template:InfoEnemy (5),
  Template:ItemInfoboxLayout (3) (the last three with no transclusion),
  IdleOn:Embargoes (1), four user sandboxes (40).
- `Module:ItemUsedIn` is on 2,294 pages and reads `UsedinExtraData` for 71 rows
  (Bonus Levels 34, Smithing Points 26, Forging 10, Secrets 1); old
  `Module:Usedin` is on 35 pages.
- Recipe and Totals are a TabberNeue `<tabber>` (`Template:ItemRecipeTabs`);
  anchors read `#tabber-Recipe`.
- Alchemy parses in 2.70 s and Smithing in 3.26 s; `Template:Skillingbonus` takes
  1.76 s of each, 1.30 s of it 118 `ItemDisplay` hover cards.

## Decisions

1. **Smithing's Production Items is a subject table** from `AnvilProductionRepo`,
   and each item page's `{{ProductionSlot}}` reads the same row: no value is
   typed on a page. Reason: the DPL's values were hand-typed on 11 pages.
2. **`Usedin/datarow` is left alone.** `Module:ItemUsedIn` keeps reading it.
3. **The pages still on `Template:InfoItem` (31) and `Template:Usedin` (35) move
   to the new item templates** with `wiki-item-migrate`, batch by batch with a
   go. InfoItem's three DPL calls then have no article caller.
4. **Item pages get GameTable's own tabs**, not TabberNeue: a section box that
   folds (full-width head, ▾/▸) and holds tabs. Reason: a tabber cannot fold,
   and its links read `#tabber-…`.
5. **A tab's anchor is its plain name** (`Protectors_Pride#Totals` opens and
   scrolls to the tab); a name repeated on a page takes its section's name
   first (`#Recipe-Totals`). Each tab strip has a switch that stacks its tabs
   as sections. Item pages first; the other tabber pages are a later task.
   Every panel stays in the page, so the stacked form needs no reload and is
   what a reader without scripts sees. A hidden tab carries
   `hidden="until-found"`, set by the gadget on load (MediaWiki's sanitizer
   may strip the value from wikitext): the browser's find reaches its text and `beforematch`
   opens the tab. Safari lacks `until-found` and finds only the open tab or
   the stacked form.
6. **`Template:Skillingbonus`'s list is drawn by one module call from bot
   data**, icons and links without per-row hover cards. Data gaps go to the
   Architect.
7. **The infobox draft is written to the maintainer's sandbox**, today's look
   beside the proposed one, at 375 px and desktop. No live page is touched.
8. Defaults stated in the round and not overruled: `IdleOn:Embargoes`'s DPL
   stays (it lists wiki subpages, not game data); Template:Boss, InfoEnemy and
   ItemInfoboxLayout go to the maintainer's delete list; the calculator options
   keep the brief's names (`page=true`, `inside=true`, `col.formula`); W60 is
   consulted before any `GameTable/styles.css` change.

## Second round (2026-10-22)

9. **The infobox look is one sheet, `Template:Infobox/styles.css`**, loaded by every
   infobox template and module before its `<infobox>`. The Slab number sits under the
   picture; the title keeps the site's font and size; a card's two star rows have seven
   columns of one width (the tier row starts at Star0 with a dash), stars at one height,
   a faint rule between columns, values on one line; a label never breaks inside a word.
   Reason: the Slab number covered the title's first letters, and the stars drew at full
   size because the wiki puts a file's class on its wrapper.
10. **Tabs have their own small gadget**, `MediaWiki:Gadget-GameTabs.js`, loaded on pages
    in a hidden category that `Module:GameTable`'s tabs add. Reason: the calculator gadget
    is 2,554 lines and item pages need only tabs.
11. **The recipe box is "Recipe" holding tabs "Tree" and "Totals"**: `#Recipe`, `#Tree` and
    `#Totals`, each unique on the page.
12. **Decision 3 revised (measured 2026-10-22):** none of the 35 pages on `Template:InfoItem`
    or `Template:Usedin` is a game item under its title (storage chests 90-99C, liquids, items
    the game no longer has, titles the wiki chose), so `{{ItemInfobox}}` cannot draw them and
    they stay on the old templates. InfoItem's three DPL card lookups are removed instead: they
    read `<page> Card`, which neither the game nor the wiki has for any of them (the visible
    text of all 31 pages is unchanged).
13. **Smithing's Production Items and the 11 item boxes read `Module:Anvil/data.json`'s
    `production` table.** `AnvilProductionRepo` treats a slot whose item the game names
    `Filler` (level 999) as padding: three such slots are left out.
14. **`{{Section Box}}` fits its content by default** (`fit=no` for the page's width); a card
    grid in a fitted box takes the page's width. **`{{Tab Box}}`** gives editors the tabs.
15. **The Menagerie's Shells to Reach column is fixed** (the maintainer, 2026-10-22: no
    column driven by the box). Each rank shows the Shells spent reaching it from rank 0; the
    rank box is GameTable's, inside the table's box, each formula on its own line in words
    until a rank is typed. The library keeps `page`, `col.formula` and the inside box for
    tables that want them.
