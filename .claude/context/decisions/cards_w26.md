# W26: cards that read well

Decisions for W26. W19's decisions 17–28 (`look_w19.md`) stand; these refine
how a card looks and how cards are reviewed.

## Measured, 2026-10-03

- Content width in Timeless: 876 px in a 1440 px window, 1339 px at 1920 px,
  361 px on a 375 px phone.
- 76 modules draw through `Module:GameTable` (239 draw calls); articles
  invoke 249 module/function pairs.
- On a desktop the upgrade form was W19's two-column list (U3): text top
  right, fields under it, so a recipe's "Recipe From" line sat between the
  materials and the numbers. Below 850 px the order was already name,
  fields, text, further lines.

## The maintainer's answers, 2026-10-03

**1. Cards in a grid at every width, 280 px minimum.**
`repeat(auto-fill, minmax(280px, 1fr))`: 4 cards at 1920 px, 3 at 1440 px,
1 on a phone. Rejected: 240 px (5 and 3) and 200 px (6 and 4, cards 213 px
wide; long effect text grows tall). This replaces W19's U3 two-column list
on a desktop.

**2. A card's order: name, numbers, text, further lines.** The fields
(chips) come straight after the name, so they line up across a row of
cards; the text follows; a further text column ("Recipe From") is last.
It is the order W19 chose for a phone and needs no markup change.
Rejected: text before numbers (the numbers then sit at different heights
across a row).

**3. A quantity is written before its item, through `{{Numdisplay}}`:**
`1x Crimson String`, `1.25 Kx Platinum Bar`, `500 Mx Guardian Mace`; the
full figure on hover. Rejected: the exact figure (`1,250x`), though the
guide's exact-price rule would allow it for a recipe.

**4. The review sheet draws through a review module.**
`Module:GameTable/review` cuts each table to its first card. Until the
stylesheet and modules are published, it draws through
`Module:GameTable/sandbox` and the sandbox stylesheet
(`User:BigCoight/sandbox/Card Review/styles.css`), and through a subject's
`/sandbox` copy where the subject's own markup changes (`Module:Anvil/sandbox`
for the quantity form), so readers see no change before the go. After
publishing it draws through the live modules, and the sheet stays as the
one page the maintainer reviews. Rejected: an inert `sample` option
published to the live `Module:GameTable` first.

**5. Defaults stated with the questions, not overruled.** Number tables
stay tables on a desktop (W19 decision 3); the frame goes on their phone
cards, on every upgrade card and on board cards, a board card's own colour
winning. The Main Page's picture square also frames an item picture drawn
inside the name (`{{ItemDisplay}}`).

**6. Small fields at the top, big fields at the foot (the maintainer,
2026-10-03, from the review checklist).** A field that names a cost or a
material is big: its head says cost, price, currency, item, liquid,
material, ingredient, recipe or requirement, or its value holds a line
break, an item (`{{ItemDisplay}}`, `{{Icons|...|text=}}`) or a picture with
a name. Big fields sit at the card's foot under a rule, label beside value,
pushed to the bottom so they line up across a row; small fields (a number,
a level, a word) stay as chips under the name. A column's `chip = 'big'` or
`'small'` overrides the rule. Checked against the ten cards the maintainer
marked: Alchemy shop, Alchemy vials, Breeding upgrades, Caverns cove and
fountain to the foot; Atom Collider, Beanstalk, Breeding genetics, Button,
Caverns amplifiers at the top.

**7. The agreed card is off the review sheet (the maintainer, 2026-10-03).**
Upgrade and recipe cards made of text, small chips and foot fields are
agreed and no longer listed for review, the odd ones included (a nested
table, a card without a name, a list). The sheet keeps the two tables
flagged on the checklist (Events box, Breeding territories), the number
cards, the boards and the plain tables: 141 of 230.

**8. A row that leads with a name is a card (the maintainer, 2026-10-03).**
"If a card looks like it can be chip, text, resource let it be that." A
table without a text column becomes upgrade cards when its first headed
column (not a picture) names the row and it has two fields more: the
naming cells start with a letter, run to 40 characters at most, and are
not a step (Level 3, Tier 2, Wave 5), a template read as the text it shows.
A table of levels or steps, two columns, entries side by side, raw data
rows, or a module's own `form` stays as it was. On the sheet 36 tables
became cards (23 number tables, 13 plain tables), no overflow at 375 px or
1440 px; this supersedes W19 decision 3's number table on a desktop for
those tables. The sheet keeps 105: the two flagged tables, 8 number
tables, 4 boards and 91 tables.

**9. Every table has a title; four more tables are cards (the maintainer,
2026-10-03).** A table or board drawn without a caption takes a default
title from `Module:GameTable/titles.json`, keyed `<module>|<table name>`
(a board's id), a `*` matching any run of text for tables named per tab,
period or colour; an article's `|caption=` stands over it. Each title is
the article's heading over the table, reworded where that heading names
something else or one page's range, and the game screen's name where the
article has none (122 keys). Nine tables with no name or a shared one
(Events box parts and uses, Alchemy quick look, Construction flags and
tiny flags, Obols fragmenting, Caverns majiks and measurements) take a
default caption in their own module. Rejected: a default caption in each
subject module (60 module edits beside W24 and W25's), article `|caption=`
edits, and titles generated from table names. Alchemy vials by level,
Colosseum waves, Construction salts and Dungeons shop draw as cards
(`form = 'upgrade'`), as the checklist asked. Measured over all 230
sample tables: no error, every table titled.

**10. After publishing (the maintainer, 2026-10-03 and 04).**
- No per-card shadow: scrolling Fisticuffs lagged with a blurred shadow on
  every card (100356). Published without a measurement; the browser pane
  was hidden and throttles frames.
- `titles.json` keeps its lower-case name, as a module's own JSON page
  beside `data.json`; `test_wiki_titles` accepts it.
- A table whose first cell is blank on any row (a group continuing the row
  above) stays a table (Alchemy gift).
- An empty `|caption=` is no caption; the module's default stands.
- Foot fields at the card text's size, labels at 85%; a foot picture at the
  size its module asks, capped at 80 px (vials 52 px, their size in the
  game; 80 px was asked first, then 52 px chosen as the game's size)
  (100382).

**11. Smooth scrolling: solid chips, opaque labels (measured 2026-10-04).**
In the visible browser pane at 1440 px, scrolling top to bottom under a
frame timer: Fisticuffs' median frame 16.7-25 ms live (up to 42 frames over
33 ms), 4.2 ms with no bot tables; the sidebars' backdrop blur, the skin's
filters and the card pictures changed nothing; plain chips gave 12.4 ms,
opaque labels 16.7 ms, both 4.2 ms. Translucent pills (rgba background and
border on rounded corners) and labels at opacity 0.75, hundreds on screen,
are the cost; the pre-W26 stylesheet (no pills on a desktop) gave 8.4 ms.
Chips in the skin's colours (`var(--base-1)`, `var(--contrast-3)` border,
3 px corners) with opaque labels: Fisticuffs 4.2 ms, Smithing Anvil Tab 2
8.4 ms (16.7 live). At 375 px every variant gave 4.2 ms.

**12. Theme-driven colours; chips back to 12 px (the maintainer, 2026-10-04).**
Probed on the sandbox stylesheet: TemplateStyles takes `var()` only in colour
positions (background, background-color, color, the colour in border,
border-top or outline), a literal colour the only fallback; it refuses var()
in border-color, box-shadow and every size, nested var(), and custom
property definitions. So corner sizes cannot be theme variables; colours
can, and every card colour now is a skin variable (the last three fixed
greys moved: key-line highlight `--accent-1`, group tint `--base-1`, foot
rule `--contrast-3`). Chips 12 px again (100471). Themes beyond light and
dark (skin-variable sets and switcher entries for `MediaWiki:Timeless.css`,
an interface admin's page) are a new task, filed by the architect.

**13. No picture square, no hover (the maintainer, 2026-10-04).** The purple
square behind a card's picture read badly (Research's shapes overflowed it)
and the hover tint suggested something to click; both removed, the picture
keeping its box so names line up (100474).

**14. Tall sprites, empty foot fields, the sigils' head (the maintainer,
2026-10-04).** A picture's box has a minimum height, not a fixed one: on
Breeding 41 of 224 card pictures (walking sprites 48 px wide, up to 82 px
tall) spilled out of their 48 x 48 box, 0 after. A field sits at a card's
foot on every card when any row's value is big, and an empty foot field
keeps its line as a dash, so cards list the same lines (Alchemy vials
Level 1 had two lines fewer and a gap). The sigils' cost column is headed
"Points per Level" (it lists all five levels). Published 100525-100527;
Module:Alchemy rebuilt on W24's 100353 after the revid guard refused the
first attempt.

**15. Vials as sprite and name; no tooltip text in chips (the maintainer,
2026-10-04).** A chip's inline-flex reaches only its value's own pieces: it
had reached {{Chancedisplay}}'s hidden text-only copy, so "1 in 3.34 K"
showed "0.03%" beside it (65 chips on Alchemy, 0 after; the percentage
stays on hover). A foot field whose column has no head draws its value
alone; vials by level draw the vial with its colour's name to the right,
no "Vial Color" label. Published 100528-100530.

**16. Cards beside the infobox; every drop table cards (the maintainer,
2026-10-04).** The list no longer clears floats (it pushed Equinox
Broadbass' drop table below the infobox: y 986, now 491 beside it); the
[Collapse] toggle is pinned to the card block's top right and the block is
`display: flow-root`, so the toggle lands left of the infobox (100917,
100918). A name's bracketed note is not measured (Bamboo Spirit's drops,
100919). Module:Enemy's drop table asks for cards (100920): Bamboo Spirit
13 cards, Amarok 58/59/28. Wind Walker's drop tables are drawn by hand in
its module, outside Module:GameTable (listed for the architect).
