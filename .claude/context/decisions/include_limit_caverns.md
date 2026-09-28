# Sailing's ship tables, The Caverns split, and the blank store rows

Read for task W2. Numbers are global across this directory. Measured on the
live wiki and build 1.22, 2026-09-27.

---

## Sailing

**266. The ship upgrade tables are computed from the game's formulas, not
carried from the article.**
- Source: `_customBlock_Sailing`'s `BoatUpgCostType`, `BoatUpgCostQty`,
  `BoatValue` and `BoatSpeed` branches, ported to Python beside
  `models/formula.py` and guarded by the game's own expression text.
- Cost at level `L` by cost type `k`: `k = 0` → `(5+4L)·(1.17−0.12L/(L+200))^L`;
  odd `k` → `(5+2L)·(1.15−0.1L/(L+200))^L`; other → `(2+L)·(1.12−0.07L/(L+200))^L`;
  floored below `1e6`, unfloored above. Every discount that reads a save is left
  out (event shop 55 is `1/(1+0.43·owned)`).
- Resulting value at level `L`: loot `5+(2+⌊L/8⌋²)·L`, speed
  `10+(5+⌊L/7⌋²)·L`, before every bonus that reads a save.
- The wiki rounds where the game floors: 796 of 3,020 loot cells and 888 of
  3,020 speed cells differ by one. All 302 resulting values agree.
- Chosen over keeping the article's numbers in one `#invoke`: the table then
  follows the game.

**267. Ship upgrade costs are drawn through `Module:NumberFormater`**, as the
game draws them (`NotateNumber(…, "Big")`), the full figure on hover. The
maintainer's choice over writing the price in full. One module call per table
counts each tooltip once, about 110 bytes; the two tables measured 1,175,433
and 1,104,394 bytes of include size as 302 template rows.

**274. New subjects live in `idleonwikibot/core/wiki/subjects/`, one module
each**, listed by `data_pages.pages()`. `data_pages.py` is 2,216 lines against a
400-line cap, and The Caverns adds many subjects.

**275. A ported game rule is guarded by a test on the rule's own text.** A test
marked `slow` deciphers the installed bundle and compares
`Sailing.BoatUpgCostType`, `BoatUpgCostQty`, and the base terms of `BoatValue`
and `BoatSpeed` with the text the port copies. A patch that changes a rule
fails the suite rather than publishing the old numbers.

**276. The ship tables are `Module:SailingShips/data.json` and
`Module:SailingShips`, with no Cargo table.** Nothing else queries these
numbers. One `#invoke` per table replaces the header and 151 rows.
- The game builds exactly 20 boats (`Boats` is created by a loop to 20); the
  table shows ship slots 1–20 and upgrades 0–150, as the article does.
- `BoatUpgCostQty` reads `Boats[t][3+2i]`: `[3]` is the loot level, `[5]` the
  speed level.

**277. A cost at or above 1e6 is published to the nearest whole.** The game
leaves it unfloored; NumberFormater draws three significant figures and a
whole-number tooltip, so the fraction never shows. Below 1e6 the game floors,
and so does the port.

## Changelog 0.1.20

**268. `Changelog/0.1.20/Items` is out of scope.** The maintainer's choice. It
stays over the include limit and in the category. It is the only one of the 116
pages using `patchnote/item` over the limit; the next is
`Changelog/1.52/Recipes` at 1,760,156.

## The Caverns

**269. Nine subpages with short titles, and a hub that keeps every heading.**
- `The Caverns/Polonai`, `/Kaipu`, `/Cosmo`, `/Minau`, `/Bolaia`,
  `/Shallow Caverns`, `/Glowshroom Tunnels`, `/Underground Overgrowth`,
  `/Sentinel Passages`.
- The hub keeps the introduction, `=Camp=`, `=The Caverns=`, each level-2
  heading with its opening text and a link to the subpage, and
  `=Hole Bonuses=`. A level-2 anchor keeps resolving on the hub.
- Each section is carried word for word.

**270. Links to a moved anchor are retargeted to the subpage.** One-off edits to
the linking pages, the redirects and the page's own self-links. Links broken
before the split (`#Bolaia the Cavern Scholar` and others) are listed, not
repaired. Resolving links are counted before and after.

**271. `{{PAGENAME}}` in moved text becomes `{{BASEPAGENAME}}`**, which renders
`The Caverns` on a subpage (main namespace has subpages). `Template:InfoCavern`'s
`[[Category:{{PAGENAME}}]]` becomes `{{BASEPAGENAME}}` for the same reason; its
only other user is `User:Yairzzz/sandbox`.

**272. Every Caverns table whose data the game holds becomes generated.** The
maintainer's choice over splitting only. About 48 tables; seven subjects are
already extracted (`HolesBuildings`, `CosmoUpgrades`, bell bonuses and actions,
harp notes, `LampWishes`, `HoleFountUPG`). Each subject's shape is asked when
reached. Confirmed in W2: all of them, one subject at a time, each with its own
go.

**278. A Caverns table is `Module:X/data.json` drawn by `Module:X`, with no
Cargo table**, as the ship tables are. The maintainer's choice. No store
template and no `Data:` page, unless another page comes to query the rows.
- **Except where the table carries notes.** A row with an editor's note — text
  the game does not hold — keeps that note on the wiki, stored beside the bot's
  rows as `TomeNote` and `NPCNote` are, so that subject gets the Cargo
  arrangement. Which tables carry notes is settled per subject.

**279. Every Caverns table is drawn from one page: `Module:Caverns/data.json`,
a key per section, and `Module:Caverns`, a function per table.** The
maintainer's choice over a module per subject. An article loads the page once
however many tables it draws; the whole set is far under the 2,097,152-byte
page cap (the villagers' EXP is 42,865). The code is
`subjects/caverns/`, one module per section and `page.py` joining them; a
Caverns change republishes every Caverns table. `Module:HoleVillagers`,
published before this and used by no page, is retired.

**280. A Caverns table shows the game's text, and the wiki keeps what it wrote.**
- A description is the game's, with its markers drawn: `@` a line break, `|`
  a space, `{` and `}` the per-level value or `(v per lvl)` /
  `(1 + v/100 per lvl)`, any other mark X. The icon font's glyphs are drawn as
  what they stand for (`访` &, `而` x; three with no word are dropped).
- A line after the first that reads the save back to the player ("Total
  Bonus: +$%", "This will happen in #") is left out: it holds no fact about
  the game.
- A column or note only the wiki writes (Buff Type, Can Appear At, the Lamp's
  Buff and Notes, collectible pages and pictures, the King Doot note, the
  harp's "(1/4 of C)", a heading's tooltip) is carried from the live article
  into the table call's arguments. Where the article's order can differ from
  the game's, by name; otherwise by row.
- Names the game draws as pictures and never writes (villagers, sediments,
  harp notes, rupies, Fountain currencies, jars, strings) are the wiki's, kept
  in `Module:Caverns` for editors.

**281. Five Caverns tables stay hand-written.** The Justice interactions (their
outcome cells explain effects the game applies outside the table), the
Justice ending lines and the Gambit challenges (in no extracted table), the
Bell actions (the project's overrides, not the game's) and the Justice
credits.

**282. Every table on the Caverns subpages starts expanded, and stays
collapsible.** The maintainer's instruction. `mw-collapsed` is dropped from
the module's tables and from the hand-written tables left on the pages.

**283. The Cove gains the upgrade tables its tab lacked, and the bot supplies
the pictures its tables draw.** The maintainer's instruction.
- The Cove's 23 upgrades are `RandoListo2[11..14]`, drawn in two tables,
  Crystal and Jeweled, after the tab's introduction. The Cove's own icons are
  glyphs of the game's icon font and have no file.
- A picture a generated table needs and the wiki lacks is taken from the
  game's sprites, named as the table draws it, and handed to the maintainer to
  upload with MsUpload; the module draws it once it is up. 84 so far:
  `HoleFountainUpg<water>_<n>`, the 12 Gooey and Quartz shapes, and
  `Schematic94`-`105`, where `Schematic<position>` is the sprite of the row at
  that position (`HoleUIbuildUpg<HolesInfo[40][position]>`).

**284. Rupies carry names the wiki keeps, and a measurement's picture is its
font glyph.**
- `Module:Caverns`'s `RUPIE_NAMES`, by the game's rupie number: 0-8 Basic Red,
  Basic Green, Basic Blue, Decent Yellow, Decent Pink, Decent Green, Elegant
  Orange, Elegant Blue, Elegant Purple; 9 Master; 10 White; 11 Dark. The
  maintainer's names; the game names none. Every table that shows a rupie
  draws its picture and this name.
- A measurement's icon is `HolesInfo[51][i]` drawn in `font-324`; `Measure
  <i> Icon.png` is that glyph (checked on 1, 6 and 15). `HolesInfo[49]` is the
  unit label (INCHES, METERS, ...), not the icon. `Measure 16 Icon.png` was cut
  so and uploaded by the maintainer.
- The Cove's upgrades, Cosmo's majiks, Bolaia's studies, the Gambit's bonuses
  and the monuments' rewards are drawn in-game as text with no per-row icon,
  so their tables have no picture column.
- Every currency picture (beside a price, a cost or a requirement) is drawn
  by the shared `Module:CurrencyIcon` / `Template:CurrencyIcon`: at its own
  size, capped by CSS `max-width` in `Template:CurrencyIcon/styles.css`
  (TemplateStyles), 24px unless the call asks for 16 or 32. A size in the file
  link would be a fixed width, and MediaWiki scales a smaller picture up to
  it. Harp notes are capped at 16px. A row's own picture keeps its size. The
  maintainer's instruction, and the template is meant for currencies beyond
  the Caverns. The Fountain's currencies are
  `HoleFountainCoin<n>`, the sprite the game draws for currency `n`.

## Store modules

**273. Every bot module that names a store template in braces is fixed, twelve
in all.**
- Nine hold a blank row today, one row in each of ten tables: `Arcade`,
  `Autolink`, `Companion`, `Item`, `ItemSource`, `Spelunking` (two tables),
  `Talent`, `TalentTab`, `Tome`.
- `Module:Autolink`'s store is `AutolinkTerm`, not an `…Store`: its comment's
  `{{AutolinkTerm|...}}` stored a row with `Term = "..."`. A search for
  `\w+Store` alone misses it.
- `Gemshop`, `ItemRecipe` and `ItemUses` name a store and hold no blank row yet;
  their next save would store one.
- A store name opening a Lua string (`'{{ItemDataStore'`) stores nothing: a
  line break comes before the first `|`, so the parser reads no template name.
  Every blank row stored had every field empty, as a bare `{{XStore}}` gives.
- The fix writes the store name without braces, built on the live text, then
  null-edits each module. Measured after: 0 rows stored under a `Module:` title
  in all 63 Cargo tables, from 10.
