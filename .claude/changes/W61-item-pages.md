---
task: item-pages-and-infoboxes
bump: minor
format: false
renderer: true
---
- **Every infobox has one look** (`Template:Infobox/styles.css`, loaded by every infobox template and module): the section boxes' and cards' frame, group heads with a rule, a hairline between rows, labels that never break inside a word, and on a phone the box at full width. The Slab number sits under an item's picture instead of over its name; a card's two star rows have seven columns of one width, stars at one height and values on one line.
- **Tabs of the wiki's own** (`T.tabs` in `Module:GameTable`, `{{Tab Box}}` for an article's text, `MediaWiki:Gadget-GameTabs.js`): a tab is linked by its name (`#Totals`), the browser's find opens a closed tab, "Show all" stacks every set on the page and is remembered, and without the script the panels read as sections. An item's recipe is a Recipe box holding Tree and Totals tabs, as wide as its tables, with Recipe From as its lead line; its sources sit in a folding box.
- **`{{Section Box}}` fits what it holds** (`fit=no` for the page's width; a card grid still takes the page's width), takes a lead line (`T.sectionStart`'s `lead`), and text written straight into a box or tab sits inside its border.
- **Smithing's Production Items and each produced item's box** read the anvil's production from the game (`Module:Anvil/data.json`, table `production`), replacing a DPL list over typed values; the game's three Filler slots are left out. `Template:InfoItem` no longer runs DPL: its card lookups found no card.
- **A table's box can sit inside its section box** with an intro and a hint, write each output's formula in words until a number is typed (one a line), and drive the table's own cells (`AtLevel(page=, inside=, intro=, hint=, word=)`, `col.formula`). The Menagerie's rank box is now GameTable's. The formula printer is `cost_formula.notation`. A note on a card goes under its text, not its picture; coins are written to fifteen figures.
- **Bonus lists draw an item's picture and link without its hover card**: Alchemy's template time 2.70 s to 1.80 s, Mining's include size 1.88 MB to 1.01 MB.
- `Wiki.console` runs a draft module through Scribunto's console without saving it.
- Measured on the live wiki: 2,885 infobox pages, 2,317 item pages and 40 bonus-list pages purged with no error; the GameTable changes rendered byte-identical on the pages already using a box. Tests ran in the worktree against the main checkout's builds (the touched files and every test importing them, 795); the whole suite was not run. Failing as on `main`: FriendBonuses and Tournament (the extracted builds lack the server history section).
