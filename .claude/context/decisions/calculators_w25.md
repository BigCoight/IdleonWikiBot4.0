# W25: calculators scoped to their table, from the bot's data

The maintainer's answers, 2026-10-03. Measurements in
[`state/W25-calculator-inventory.md`](../state/W25-calculator-inventory.md).

**1. The wiki owns its calculator gadget: a copy of mediawiki.org's script
with the game's additions.** `MediaWiki:Gadget-Calculator.js` holds the
script itself (`Gadget-Global-Calculator.js`, revision 8138392, CC BY-SA,
attribution kept) instead of loading it from mediawiki.org. Every existing
`{{Calculator}}` field and note formula keeps working unchanged. Added:
numbers written as the tables write them, the game's formula kinds as
formula functions, a level box the bot writes as `data-` attributes, and CSS
matching the cards. The bot never edits `MediaWiki:` pages: the JS and CSS
are written in the repository, tested on a local page with real rendered rows
and on the sandbox through a one-line loader in the maintainer's own user
JS, and installed by the maintainer, who replaces today's one-line loader.
The definition line and gadget name stay; brief question 2 (removing the old
gadget) falls away. Rejected: keeping mediawiki.org's script (it cannot
write numbers the game's way) and a gadget written from scratch (every
existing field would need migrating).

**2. One scope is one drawn table.** `Module:GameTable` marks each table or
card list it draws `calculator-container`; the script evaluates a container's
fields together and renames a duplicate id inside it. A table drawn twice
computes in both copies (measured on Arcane Cultist's Tesseract cards), and
rows of one table still read each other: Wand Drops and Ring Drops read
Fractal Tesseract's `bonus39`. Field names are unique within a table.
Rejected: a scope per row or card (scopes do not nest, so a note reading
another row gets NaN).

**3. Every row with a per-level fill gets a level box, with a switch.** On by
default for every row with a `{N per level}` fill; `level = false` in a
table's `T.draw` spec turns it off, and an article's `#invoke` may override
the spec with `|level=` as it does `|style=`. A table past the script's 200
fields per scope is checked before publishing.

**4. Computed numbers are written like the tables'.** Per field, as the
guide's Numbers section: an amount through the game's ladder
(`Module:NumberFormater`'s rules, ported to the gadget), a price in full with
separators (the game draws `ReefCost` in comma notation).

**5. A row's level box is `lvl<row key>`, and notes read it.** Tesseract's
Wand Drops (key 5) has `lvl5`, Coral Reef's Gallery (key 4) `lvl4`.
`Data:Tesseract Notes` drops its three `{{calculator|id=lvlN}}` inputs and
keeps its formulas word for word; `Module:CoralReef`'s `coralN_lvl` becomes
the row's `lvlN`. One level input per row. Each page is one edit with a go.

**6. A computed value's hover shows the notation it replaced and the full
figure.** Before a level is typed a cell reads as today (`+{5 per level}%
Quality`). After, it shows the value the game's way, and its tooltip holds
the notation and, where the ladder rounded, the exact figure: Wand Drops at
level 1500 shows `7.5 K%`, hover `5 per level = 7,500`; the Gallery coral at
level 5 shows `+15%`, hover `3 per level`.

**7. The Exotic Market is drawn from the bot's data, in W25 and first** (the
maintainer, overriding the brief's scope for this item). The repository
exists (`ExoticMarketUpgradeRepo`: 80 rows in 1.22, of which rows 60-79 are
the placeholder `NAME_MAGNI` and are left out; 60 upgrades, as the wiki's
hand-written table). Each row publishes its curve in the shape agreed with
W24 (W24 decisions 666-667: W24 owns `shared.curve()` and `Module:PerLevel`'s
notation, W25 the `data-` markup and the gadget). W25 adds an `exotic` table to `Module:Farming/data.json`
(`subjects/farming.py`), a `Module:Farming` function drawing it, keeps the
editors' `Module:ExoticMarket` `when` for the Next Available column, and
replaces the 60 hand-written rows on Farming with one edit. Each wiki write
with its own go. The gadget work follows.

**8. The Exotic Market is a table** (`form = 'table'` in `p.exotic`'s spec):
it sorts by Next Available, this week's rows first, which cards cannot.
Published 2026-10-03: `Module:Farming/data.json` 100278, `Module:Farming`
100279 and 100291, Farming 100292 (the 60 `{{ExoticTableRow}}` calls
replaced by `{{#invoke:Farming|exotic}}`). Measured after purge: 60 rows, 120
calculator fields, 60 unique level ids, 0 errors, anchors kept; formulas
equal the old table's at levels 1, 100 and 1000 except Datadigging, which
rounds up as the game does. `Template:ExoticTableRow` is used by no article
and stays, the editors' template.

**9. The two-width check uses the browser pane, read-only.** The sandbox
pages are opened at 375 px and 1280 px, measured and photographed; nothing is
edited and nobody logs in there. In the pane, mediawiki.org's script never
finishes loading (`ext.gadget.Global-Calculator` stays "executing", on the
live Farming page too), so the gadget's behaviour is checked by loading the
raw script into a blank tab with the page's rendered rows.

**10. Per-level notation is W24's `Module:PerLevel`** (W24 decisions
666-667). The bot publishes a fill's curve
(`{"kind", "per" | "x1", "x2", "base", ...}`); `PerLevel.text(curve, form)`
writes it (`value`, `multi`, `up`); W25 adds the `data-` markup inside it
and the gadget reads it. A multiplier fill writes no `x` (W24's rule, live
2026-10-03): the game's own `x` after `}` completes it, and a bare cell adds
its `x` at the call. `p.exotic`'s strip of a trailing `x` is a no-op since,
and goes with the next `Module:Farming` edit.

**11. The gadget is tested on the wiki from the maintainer's user JS.** The
bot wrote the build to `User:BigCoight/Calculator.js` (100296, identical to
`wiki/MediaWiki_Gadget-Calculator.js`) and the fixture page
`User:BigCoight/sandbox/W25 Calculator` (100297). The maintainer unticks
Calculator in Special:Preferences (and saves) and loads the user JS from their
own `common.js`, so the old and new scripts never run on one page. **idleon.wiki
refuses `index.php?action=raw` with 403** (an HTML page, which a browser will
not run as a script), so a user JS page is loaded through `api.php`'s
revision content and `$.globalEval`. Measured on the live sandbox, logged out,
with the hook fired by hand (the browser pane never fires
`wikipage.content`): Wand Drops 1500 shows `7.5 K%` (hover `5 per level =
7,500`), Gallery 10 `+30%`, Sproutluck I 1000 `3.5x`, Datadigging 1000 `+3`,
the two Tesseract copies 50% and 500%, and an emptied box restores the
notation. The built file
comes from `.claude/scratch/W25/build_gadget.py`: mediawiki.org's revision
8138392 plus five exact replacements, each asserted to match once.

**12. A table with a level box adds `Category:Pages using gadget Calculator`,
in every namespace.** The gadget's definition loads it only on pages in that
category, and `Template:Calculator` adds it everywhere; `Module:GameTable`
does the same wherever it draws a level box. A stated exception to
"categories on articles only": it is the gadget's loading switch, not a topic.

**13. `Module:PerLevel`'s `p.text` returns the fill as a span**:
`<span class="gt-per" data-kind data-per data-base data-x1 data-x2 data-every
data-offset data-counter data-form>{…}</span>`, the notation unchanged inside.
Every fill in every subject is marked with no subject change; the gadget acts
only on a fill inside a row naming its level box (`data-gt-level`).
`p.plain(curve, form)` returns the bare notation for a place a span cannot go
(an HTML attribute, a link label). Built on the live module with W24.
Published 2026-10-03: `Module:PerLevel` 100302 (built on W24's 100298;
`p.plain` equal to the old `p.text` on 13 curves), `Module:Farming` 100303
(`p.exotic` calls `p.plain`: its fills sit in its own calculator fields). W24
merges the module text into its copy; a new curve key goes into the module's
`FIELDS` and the gadget's `curveFormula` together.

**14. Two gadgets side by side, for now (the maintainer, 2026-10-03).** The
wiki-owned script is a gadget of its own, `GameCalculator`
(`MediaWiki:Gadget-GameCalculator.js`, its own definition line, on by default,
loaded on pages in `Category:Pages using gadget GameCalculator`). Its build
renames every class and id of mediawiki.org's script (`calculator-field` to
`gtc-field`, `calculator-container` to `gtc-container`, `calcdisambig-` to
`gtcdisambig-`), so each script sees only its own fields and both run on one
page. The `Calculator` gadget and `Template:Calculator` stay exactly as they
are. This supersedes decision 1's replacement and decision 11's unticking;
the overhaul of every calculator onto the new gadget comes later.

**15. `Template:GameCalculator` writes the new gadget's fields**, as
`Template:Calculator` writes the old one's, with the same parameters. A note
that reads a row's level box uses it (decision 5 stands on it): the
Tesseract notes move their fields to `{{GameCalculator}}` and drop their own
level inputs.

**16. Level boxes keep to their limits (the maintainer, 2026-10-03).** Min 0
(an unbought upgrade), max the row's max level in the game's data where it has
one (Fractal Tesseract 50; the corals 15, 10, 12, 10; 22 of the 59 Tesseract
upgrades), none where it has none; whole levels. A typed level outside them is
clamped and the row computes there. The hover is the wiki's own
(Extension:SimpleTooltip, as `{{Numdisplay}}`): the formula and, where the
ladder rounded, the full figure.

**17. W25 overhauls every calculator onto GameCalculator (the maintainer,
2026-10-03, overriding the brief's scope).** The eleven `MediaWiki:Common.js`
calculators (skills and talents, family bonus, farm market, guild bonus, post
office boxes, stamps, statues, prayers, golden food, cauldrons, bubbles) move
to GameCalculator fields: their templates rewritten, a page-wide input scope
for values from outside a row (a cauldron's cost-reduction, vial and bargain
levels), and functions for formulas too long to write inline (bubble
material cost). Their `Common.js` code is removed by the maintainer once
nothing uses it. Then every `{{Calculator}}` moves to the new gadget. The old
gadget runs beside the new one until the last page has moved.
Measured 2026-10-03 on `User:BigCoight/sandbox/W25 Calculator` (100349;
`Template:GameCalculator` 100347, test gadget 100348), both scripts loaded and
the content hook fired once: GameCalculator took 11 fields and Calculator 36,
none left unclaimed; Wand Drops 1500 `7.5 K%` (hover `5 per level = 7,500`),
Fractal Tesseract typed 80 reads 50 and `1.5x`, typed -3 reads 0, Gallery 9
`+27%` and next level `2,749`, Sproutluck I `3.5x`, Datadigging `+3`; the old
gadget's two Tesseract copies 50% and 500%.

**18. Page-wide inputs are page fields, read by name (the maintainer,
2026-10-03).** Every GameCalculator field outside a `gtc-container` is a page
field, and can be read by any formula on the page: a name a scope does
not define is looked up among the page fields, and a change to one refreshes
every scope that reads it. A cauldron page's settings box (cost reduction, vial
and bargain levels, Prisma bonus, the SMRT checkbox) is such a set, and may sit
anywhere on the page.

**19. Two-way inputs are kept.** A level box and its percent-of-max box (stamps,
bubbles), a quantity and its target bonus (golden food), a level and its target
bonus (statues) compute each other, as today; each inverse is a named function.

**20. The move goes bot's templates first.** 1: `Template:ItemStampBonus`
(128 articles), `ItemStatueBonus` (32), `ItemGoldenFoodBonus` (17), `Boxdata`
(Post Office/calculator). 2: the editors' `Template:Talent` (24),
`FamilyBonus` (22), `Bubble` with the four cauldron pages' settings boxes,
`Stampdata`, `FarmUpg`, `Guildbonus`, `Prayer`. 3: every `{{Calculator}}`.
Each template keeps its name and parameters, so its callers do not change;
each page is one edit with a go; the maintainer removes a calculator's
`Common.js` code once its last page has moved.

**21. Pictures are kept.** `format=coins` writes a number as the game's coin
pictures (Common.js's `coindisplay`); a picture field shows a file named from a
computed number (the Farm Market's `FarmCrop<N>.png`), by `Special:FilePath`.

Built 2026-10-03: the gadget's functions `decaypct`, `decaylevel`,
`adddecaypct`, `adddecaylevel`, `lavalog`, `goldfood`, `goldfoodstack`,
`bubblecost`, `atomcost`, `stampgold`, `stampmaterial`, `prayercost`,
`statuecost`, `guildtotal` and `crop` equal `Common.js` revision 91245's own
code on 75,000 random inputs (`.claude/scratch/W25/functions.test.js`).

**22. Step 1's templates give `Common.js`'s results (measured 2026-10-03).**
Each draft rendered on its live article through TemplateSandbox, placed beside
the live `Common.js` block, and fed the same inputs in the browser pane: Tomahawk
Stamp (decay) 12 inputs and Sword Stamp (add) 11, every bonus, coin, percent,
level and material figure equal; Health Statue 11 inputs equal; Golden Meat Pie
10 of 11 equal; Post Office/calculator 576 figures (24 shipments, 8 levels, 3
bonuses) equal to the old raw figure written through the game's ladder.
Changed on purpose: the material line's sentence appears once (`Common.js`
writes it twice below the offset); a food target no stack up to 10,000 reaches
shows stack 0 with bonus 0 (`Common.js` kept the previous stack's bonus beside a
0); a shipment's bonus is written through the ladder (`Common.js` wrote the raw
float); a stamp bonus drops `toFixed`'s trailing zeros (12, not 12.000). The
gadget's functions equal `Common.js` on 507,000 random inputs, the inverse ones
computed in its own order so a .5 level rounds as it did.

**23. Step 2's drafts give `Common.js`'s results (measured 2026-10-03/04).** Built by
`.claude/scratch/W25/step2_drafts.py` from each live template (kept beside it):
`Template:Talent`, `FamilyBonus`, `Guildbonus`, `Prayer`, `Stampdata`, `FarmUpg`,
`Bubble`, and the four cauldron articles' settings boxes as page fields with
the `cauldDiv` wrapper removed. Compared on the live pages with `Common.js`'s own
code bound to the old blocks: Squire's 15 talents (120 inputs), FamilyBonus on
five class pages covering decay, intervalAdd, decayMulti and no talent box (35
inputs, to the two decimals), Guild Bonuses 103 of 108 (the 5 others the
`special1` bonus, a kind since added), Prayers 171 of 171, Apple Stamp 9 of 9,
Farming/Market 126 of 128 (two costs past 1e18 written differently) and Power
Cauldron's 35 bubbles in two settings scenarios (every material cost and atom
count equal). Every article using the eleven drafted templates renders with its
draft: 233 articles, 3,086 fields, 0 errors, 0 leaked braces
(`.claude/scratch/W25/coverage.py`).

**Rules found on the way (for the wiki guide):**
- A `#replace` (ParserFunctions) is capped at 1,000 characters; a replacement
  that inserts a GameCalculator field is `{{#invoke:String|replace|source=…|pattern=…|replace=…|plain=true}}`
  (Lua, no cap; `plain` keeps `%` literal; a named argument is trimmed).
- A replacement must not run over text that already holds an expanded field
  when its mark is `]`: the field's category link ends in `]]`.
- TemplateSandbox renders an article with one template replaced by a draft:
  `action=parse` with `page`, `templatesandboxtitle`, `templatesandboxtext`,
  `templatesandboxcontentmodel=wikitext`. Nothing is saved.
- idleon.wiki answers `index.php?action=raw` with 403 and does not run a
  user's `common.js`; a test script is loaded from the console through
  `api.php` (revision content) and `$.globalEval`.
- In the browser pane a page's scripts sometimes fail to load (`mw.hook`
  missing); reload the page.

**24. GameCalculator is installed (the maintainer, 2026-10-04).**
`MediaWiki:Gadget-GameCalculator.js` 100427 is byte-identical to build
ed9fceae; `MediaWiki:Gadgets-definition` 100428 carries
`* GameCalculator[ResourceLoader|default|categories=Pages using gadget GameCalculator]|GameCalculator.js`
below Calculator's line. On the sandbox, logged out, the module is "ready" and,
with the content hook fired (the browser pane never fires it), takes the 11
fields and computes as the test copy did.

**25. The drafts are tested in the sandbox before any template is published
(the maintainer, 2026-10-04).** `.claude/scratch/W25/sandbox_pages.py` built 25
pages under `User:BigCoight/sandbox/W25 Calculators/` (100429-100453): the 11
drafts copied to `/Template/<Name>`, and 14 test pages calling the copies with
the articles' real arguments (stamps, statues and foods from
`Module:ItemSections` run in the console with internal names; shipments and
the market from their modules with the template call turned into text; guild
bonuses and bubbles from `raw=1`; prayers, Stampdata and family bonuses from the
articles; Squire's talents from Cargo; the cauldrons with their settings box as
page fields). Parsed: 14 pages, 1,996 fields, 0 errors, 0 leaked braces, every
page in the gadget's category; red links only the live page's own
(`Bubble N Chains.png`) and Stampdata's picture named after its page. On the
Power Cauldron page, the installed gadget took all 214 fields, and a settings
change (cost reduction 120, then SMRT) recomputed the bubbles' costs.

**26. One level box per row; a fill outside any row gets its own (the
maintainer, 2026-10-04).** In a table row or card drawn by `Module:GameTable`,
one level box drives every fill in it (decision 5): Atom Collider's Neon, whose
two fills come from one atom level, is typed once. A fill (`span.gt-per`) that
sits outside every row and every `Module:GameTable` block (page text, a notes
page, a paragraph) gets its own small level box, made by the gadget beside it.
Hover on each value shows its formula (decision 6). The row boxes come with the
`Module:GameTable` work after W26 merges; the per-fill box is the gadget's.

**27. Steps 1 and 2 published (the maintainer's go, 2026-10-04, after the
sandbox test).** Each page written only on the revision its draft was built on
and read back identical: `Template:ItemStampBonus` 100478, `ItemStatueBonus`
100479, `ItemGoldenFoodBonus` 100480, `Boxdata` 100481, `Talent` 100482,
`FamilyBonus` 100483, `Guildbonus` 100484, `Prayer` 100485, `Stampdata` 100486,
`FarmUpg` 100487, the four cauldron articles 100488-100491 (settings box as page
fields, `cauldDiv` gone), then `Template:Bubble` 100492. `Common.js`'s eleven
calculator blocks now run on nothing; the maintainer removes them. The old
`Calculator` gadget still serves Arcane Cultist's notes, Coral Reef and
Farming's Exotic Market until step 3.

**28. The gadget loads where a fill is printed (the maintainer, 2026-10-04).**
`Module:PerLevel` 100531 (on W24's 100423; W24 agreed): `p.text` adds
`[[Category:Pages using gadget GameCalculator]]` after each fill. 19 articles
print one (648 fills) of the 2,405 that load the module; all purged, 0 errors,
all in the category. Also published that day: build 5cfa1f11 reinstalled by the
maintainer (100515); the stamps' upgrades-left line given its space and capital
(`Template:ItemStampBonus` 100523, `Template:Stampdata` 100524; a named argument
is trimmed, so a leading space is written `&nbsp;`).

**29. The hold on `Module:GameTable` is lifted (the maintainer, 2026-10-04).**
W26's styling is done and W26 is on fixes and touch-ups; W25 builds the row
level boxes now, on the live module (100529, equal to W26's branch copy), and
agrees the publishing order with W26 as it did with W24 for `Module:PerLevel`.

**30. The level box and the calculator mark (the maintainer, 2026-10-04).**
`Module:GameTable`'s level box is an input shaped like a chip: the chip's
border (`--contrast-3`), radius 12px, surface (`--base-1`) and 0.85em font, the
placeholder `Lv` in place of a label, as wide as the row's max level has digits
(3 without a max) plus the room Chrome keeps for the number arrows; on a card it
is pinned to the head's right end. Every box the reader types into (a number or
text field, any page) carries the calculator mark: a small calculator drawn by
the gadget inside the box at its left, in the box's text colour, at 60% opacity.
Chosen over the + − × = grid, a dial and a double chevron (shown on live Sushi
Station cards), and over an uploaded SVG file, which could not follow the skin.

**31. Every gadget box follows the theme; Sushi loses its base column (the
maintainer, 2026-10-04).** The gadget writes one stylesheet: a typed box or a
list takes the chip's surface (`--base-1`), border (`--contrast-3`), radius
12px and the text's font and colour, drawn border-box; a sized box
(`data-calculator-size`) also holds its 18px of padding and border; a tick box,
a choice or a slider takes `--accent-1`. A page's own style on a field still
wins. `Module:SushiStation`'s sushi table drops `Base Value / Level` (the
knowledge fill's box carries it). Build 11d25727 (the mark) installed as
revision 100916; build fa25ee53 (the theme) is the next to install.

**32. A box widens with its digits (the maintainer, 2026-10-04).** A box given a
width (a level box, a sized field) is drawn for its digits:
`data-calculator-size`, else as many as its max has (at least 2), else 3. Typed
past them it widens a digit at a time up to 6 digits; past 6 it scrolls. A box
at its natural width (a template's field without a size) keeps it. Build
8a6fc6ee; test copy `User:BigCoight/Calculator.js` 100944.

**33. Level boxes published (the maintainer's go, 2026-10-04).** Gadget build
8a6fc6ee installed by the maintainer (100945). `Module:GameTable` 100953 (on
W26's 100919) and `Module:SushiStation` 100954 (on W24's 100312), each written
only on its base revision and read back identical; W26 and W24 took both into
their copies. The 19 articles that print a fill purged: 602 level boxes, 0
errors, all in the gadget's category, Sushi without its base column. All 2,824
pages that use `Module:GameTable` render without a module error. Sandbox pass:
`User:BigCoight/sandbox/W25/Changes` and 19 article pages (100922-100941),
`User:BigCoight/Calculator.js` 100944.

**34. Step 3 drafted; the box and its mark sit in a label; a card's box is
pinned top right (the maintainer, 2026-10-04).** `Module:GameTable` (on W29's
100980): a row also gets its level box when a cell's calculator formula names
it (`lvl<key>`), and a card's box takes `align-self:flex-start`.
`Module:Tesseract`: each row's box is capped at the upgrade's max level.
`Data:Tesseract Notes`: Wand Drops, Ring Drops and Fractal Tesseract read
their rows' boxes (`lvlWand_Drops`, `lvlRing_Drops`,
`lvlFractal_Tesseract`); an empty box reads as the curve, Fractal as 1.
`Module:CoralReef`: Level Cost is the next level's cost at the coral's box,
none at the most levels. `Module:Farming`: the Exotic Market's bonuses are
`Module:PerLevel` fills. In the formula language `ifnan(x, then, else)` is a
test; a default is `coalesce(x, 0)`. Gadget build 7f11c695: the mark's
wrapper is a `label`, because the site's `.tooltip > span` rules hid and moved
it inside Template:Bubble's percent tooltip (reported by W26).

**35. Step 3 published (the maintainer's go, 2026-10-04).** Gadget build
7f11c695 installed by the maintainer (101014). `Module:GameTable` 101009 (on
W29's 100980), `Module:Tesseract` 101010, `Data:Tesseract Notes` 101011 (a
one-off edit), `Module:CoralReef` 101012, `Module:Farming` 101013, each on its
base revision and read back identical; W24 took Farming and CoralReef into its
copies. 24 articles with level boxes purged: 717 boxes, 0 errors, 0
Calculator-gadget fields. All 2,827 pages that use `Module:GameTable` render
without a module error. `Template:Calculator` is used only on two sandbox pages.

**36. A table's level box sits at its cell's top right (the maintainer,
2026-10-04).** In a table the box is the title cell's first line, right-aligned
(`display:flex;justify-content:flex-end`), and a row holding a box is
top-aligned (`vertical-align:top`, merged into the row's own style). Floating
the box beside the name was tried and left: in a narrow name column some names
wrapped under it. `Module:GameTable` 101057 (on 101009), read back identical;
the 24 articles purged: 717 boxes, 0 errors, 165 in table cells. Modules that
write per-level text themselves (Classes' family bonuses, Spelunking, Tasks,
Worship, Clamworks, one Caverns line) are W28's, handed over through the wiki
agent; `Module:PerLevel` lacks an `intervalAdd` kind for Classes.

**37. A table's level box sits on the title's line (the maintainer,
2026-10-04).** Replaces decision 36's own first line. A title cell of one line
(a name) is a flex row, the name then the box, so the column widens to hold
both and no word is clipped; a cell of several lines (a whole card) has the box
floated right before its text, beside the card's title. Rows with a box stay
top-aligned. `Module:GameTable` 101065 (on 101057), read back identical; the 24
articles purged: 717 boxes, 0 errors (Farming 14 floated, 60 in a flex row;
the cauldrons' Quick Look 32-33 each in a flex row).
