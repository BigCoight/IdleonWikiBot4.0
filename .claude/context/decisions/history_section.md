# The History section on entity and system pages

Decisions for the History drawn from the nested changelog on entity pages (an item, an enemy) and system pages (Arcade, Spelunking). Asked on the live `Module:Changelog/1.23/data.json` rows (2026-10-21).

## 1. A footer call at the foot of the article

Every entity and system page ends with `{{History}}`, which draws a `== History ==` section. The call is added to each article as a one-off edit, in batches with the maintainer's go; no bot marker is stamped. The call carries no rows: the page's entity or system is found from the page itself.

- **Why**: a wiki's history sits at the page's foot. An infobox draws at the top and Lua cannot tell which call on a page is its last, so neither the infobox nor `Module:GameTable` can place a footer. Item pages end `{{ItemUsedIn}}` and enemy pages `{{EnemyDropTable}}`, all bot templates; system pages end in the editors' text (Arcade `{{#invoke:Arcade|beyond}}`, Spelunking `{{SkillMasteryTable|Spelunking}}`).
- No version footer existed: the wiki's `Patchnote*` and `ChangelogHeader` templates are used only on `Changelog/*` pages.

## 2. A system page groups by build, then by table

Each build that changed the system is a fold, and inside it each changed table (named as on the changelog page, without its place's words) with its rows. Every table the build changed is listed.

## 3. Nothing is capped

The newest build is open, older builds folded; every changed field is drawn, before → after. Compacting is folding only; a cap applies only where a measured page passes the 2 MB include cap, and is then agreed on the measured numbers.

- **Why** (the maintainer): "try fit everything changed".

## 4. An entity page shows only the entity's own rows

An entity page draws the rows that are the entity: a row whose name is drawn through its display template (`{{ItemDisplay|X}}`, `{{MonsterDisplay|X}}`) on X's page, so Magni Pufferfin draws its Enemy row and its Companion row, and Magni Pufferfin Card its Card row. A row of another table that only names the entity in a field (an enemy's drop of Magmaspike, a recipe using it) is not drawn there: sources and uses belong to their own pages.

- **Why** (the maintainer, on the sandbox): "it should only show changes to the item, not things like used in … it also shouldn't show sources".
- Superseded: rows naming the entity in their fields, drawn whole (asked first on the 1.23 rows).

## 5. Introduced is read from the archive

Each row's introducing build is the first archived build whose data holds its key, read from every archived build's data artefact by the slice writer. A row in the earliest archived build reads "before 1.00".

- **Why**: exact now, without waiting for every build's changelog to be filled.

## 6. The template is `Template:History`

## 7. An entity page heads each table by system › table

`Enemies › Enemy`, `Alchemy › Alchemy Bubbles › Bubble`: the full path, as the build page names it.

## 8. Introduced on every entity page

The index lists every entity the newest build names through a display template, with its introducing build, whether or not it ever changed. Its size is measured before a send.

## 9. Talents' history is on the system page

Talents have no page of their own (`Roll Da Dice` redirects to `Special Talents`), and the changelog names a talent row in plain text; their changes are drawn in the History of the system page drawing the talent table.

## 11. The footer is its own module

`Module:History` draws it, reading `Module:History/data.json` and `Module:History/<area>/<system>/data.json`; `Module:Changelog` keeps the build pages and exports its row drawing (`count`, `counted`, `rows`, `badge`, `anchor`, `STYLES`) so a row reads the same on both.

## 12. Tables fold, new first, narrow things share a line

Within a build, each table is its own fold (open in the newest build, folded in older ones), holding its new rows first, then changed, then removed, each row drawn with its fields. A table the build brings is one line linked to its place on the build's changelog, never its rows. Rows sit in a grid, several to a line where narrow; a row whose longest line passes 60 characters takes the whole width. Inside a row, narrow fields flow several to a line and a group of fields keeps its own (`Template:History/styles.css`).

- **Why** (the maintainer, on the sandbox): new rows belong in the history, a new table's rows do not; inner sections collapse like the changelog page; condense narrow changes.

## 13. A list's changes are grouped by kind, without places; odds are chances

A field holding a list (drops, rewards, costs) on a changed row is drawn as Added, Changed and Removed lines (new first), each naming its entry, never its place in the list (`Drops › 2`). A new or removed row lists its entries. A drop's odds are drawn through `{{Chancedisplay}}` ("1 in 100 M"), written positionally from the drop's chance; the changelog page follows the same rules, being drawn by the same code.

- **Why** (the maintainer, on Magni Pufferfin's 1.23 drops): a changed chance and a new drop drawn alike under numbered lines read as one change. Places and raw `1x10^-8` text break the rule that a line shows only what a player cares about, and the guide's chance rule.

## 14. A footer sits beside the infobox

`.cl-history { display: flow-root; }`: the footer sits to the left of a floated infobox, narrowed by it, as the cards' block does. On the card page its boxes first ran under the infobox; `clear: both` then pushed the whole footer below it, leaving its heading over an empty gap, which the maintainer refused ("this should float to the left").

## 15. An entity is its kind and its key, never its name

An item page draws the item's rows (its item row, its card row where the item is a card, whose stats come from the card, its recipe, its own stat tables); an enemy page draws the monster's rows. The index is split by kind (`item`, `enemy`, `system`), and the article call names the kind: `{{History|item}}`, `{{History|enemy}}`, `{{History}}` on a system page, written by the article migration from the page's infobox. An item and a monster sharing a name (the item Copper Ore and the ore node Copper Ore) are two entities and never share a History.

- **Why** (the maintainer): "An item is an item, not an enemy. Sometimes a card is an item though, but the stats come from the card. Shared internal names do not mean they should be in the same page."
- Rows of other tables naming the entity (drops, uses, sources) stay off its page (decision 4).

## 16. A page near the include cap draws builds while they fit, then links

Each build in a slice carries its rendered size (data bytes × 5, measured on the 1.23 sandbox: Spelunking 4.8, Alchemy 4.3). `wiki-changes` measures each system article's room: the 2,097,152-byte cap, less what the article renders to without its History call, less a 50,000-byte margin (`Wiki.include_size`, an `action=parse` limit report; nothing saved). The footer draws the newest build always, then older builds while their sizes fit the room, and each remaining build as one line with its counts, linked to its changelog. Entity pages are small and have no room. `--offline` writes without measuring.

- Measured 2026-10-22: 38 of 40 system articles (Enemies and Merit Shops have none) in 101 s; tightest Spelunking 13,305 bytes of room (it renders 1,960,959 without a History), then Cards 347,850 and Gem Shop 368,334.
- **Why** (the maintainer): everything changed is drawn where it fits; a page never stops expanding its own tables.

## 17. A page whose History does not fit gets a History subpage

Superseding the per-build links of decision 16: where a system's whole History does not fit its article's room, the index marks it (`subpage`), the article's footer draws its newest build and "Full history: <title>/History", and the subpage (`Spelunking/History`, holding `{{History|page=Spelunking}}`) draws every build with the whole include budget to itself. `wiki-changes` lists the pages that need one (`History SUBPAGE`); each is created with the maintainer's go. Measured 2026-10-22: Spelunking only.

- **Why** (the maintainer): "for big pages, history is its own subpage".

## 18. A monster's own page is an enemy's, a node's, a boss's or a dungeon enemy's

`{{History|enemy}}` goes on a page carrying `EnemyInfobox`, `NodeInfobox`, `BossInfobox` or `InfoDungeonEnemy`; `{{History|item}}` on one carrying `ItemInfobox`. A monster whose title is an item's or an NPC's page has no page of its own and gets none.

- **Why** (the maintainer): "Bosses and their nodes need their own history."
- Measured on the 1.23 index: 137 enemy pages carry `EnemyInfobox`, 31 `NodeInfobox`, 23 `InfoDungeonEnemy`, 6 `BossInfobox`; 60 enemy titles are item pages and 9 NPC pages.

## 19. One History per page; a redirected system is drawn on its article

A system whose title redirects (`Deathnote` to `Death Note`, `Royal Armory` to `Royal_Guardian#The Royal Armory`) is filed under the article the redirect names, resolved by `wiki-changes` when it measures rooms; systems sharing an article, and an entity and a system sharing a title, are merged into the one footer, drawn at the article's foot. An article holds one call: a system's article that is also an entity's takes the entity's call. A redirect to a page that is not an article (`NPCs` to `Category:NPC`) leads nowhere and the system has no footer.

- **Why** (the maintainer): "always the article foot"; "One history per page. Need to merge them."

## 20. A system page shows each table's latest change; its subpage holds every build

A system's article draws, for each changed table, only that table's most recent change, and links `<page>/History`, which draws every build. Every system page gets the subpage, replacing the room rule's subpage-only-where-it-does-not-fit (decision 17). Entity pages (items, enemies, NPCs) keep their full History in place. **The latest changes are grouped under their builds** (1.23 → Upgrade; 1.22 → Knowledge Bonus, Sushi), chosen over each table under its own head naming its build, after both were drawn on the sandbox for Spelunking, Gaming, Gem Shop, Sushi Station, The Clamworks (a new table in 1.23), Sneaking (four tables in 1.23), Luminous Menagerie (a new system) and Arcade.

- **Why** (the maintainer): "Last update on the main page for each table then a subpage for all changes going back. Unless it's an item, then they can have the full history."
- **NPC pages get their full History too** (the maintainer): an `npc` kind, the rows of repositories keyed by the NPC's name (`NpcRepo`), declared on those repositories. The sandbox draws Wavey Wayne and Jelly (whose page also holds Jelly Operation's History, merged).

## 21. A field's label is a chip

A field's label (`Unlock description`) is drawn as a small rounded chip in the skin's colours, as GameTable's card chips are, and the game's text follows in its own type, so a label never reads as game text. In `Template:History/styles.css`.

- **Why** (the maintainer, on Sushi Station's Bubba Grand Salmon): make the parameter "more distinguishable that it is indeed a parameter, and not game text".
