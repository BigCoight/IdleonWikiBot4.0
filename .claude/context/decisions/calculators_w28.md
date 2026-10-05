# W28: calculators for every cost and bonus the bot knows

The maintainer's answers, 2026-10-04. Builds on W25's GameCalculator gadget
(`calculators_w25.md`).

**1. An upgrade's cost calculator sits in its card.** The row's existing level
box (W25 decisions 5 and 26: one box per row) also drives cost lines at the
card's foot. With the box empty the card reads as today. Rejected: one
calculator per table above it, and both.

**2. A card shows the next level's cost, the cost spent to reach the level, and
the cost from it to max.** The box holds the reader's level L: next level is
the cost at L, spent is the sum over levels 0 to L-1, to max is the sum over L
to max-1. A row with no max shows next and spent only. Real row: Upgrade Vault
Bigger Damage at 100: next 1,375.88, spent 37,930.76, to max 4,298,515,260.
Rejected: a total from 0 only, and a second "to" box per card (it breaks one
box per row).

**3. Costs are the game's before the player's discounts**, said on the card,
as the tables say today. Rejected: a page-wide reduction box, and an input per
discount system.

**4. A cost rule reaches the gadget as a formula in the data.** Each row
publishes its cost expression in the gadget's formula language, written by
the subject module; the bot computes its own published totals from the same
expression, so a table and its calculator cannot disagree. The gadget gains
one generic sum over levels, once; a new subject needs no gadget reinstall.
Measured before choosing, 24 cost rules in the 1.22 code with discounts
removed: `A·g^L` 8 (Coral Reef, Coral Kid, Royal Armory, Salt Lick, Poppy,
Sushi Station, Wind Walker, Fountain type 0); `(a + b·L)·g^L` 4 (Atom
Collider, Caverns Measurements, Fountain type 1, Orion); `L + (a + L)·g^L` 3
(Upgrade Vault, Grimoire, Zenith Market); `a + b·L + L^p` 4 (Arcade, Clam,
Hoops, Darts); unique 4-5 (Jelly Operator, Dungeon items, Jade Emporium, Wind
Walker's surplus rows, Summoning unread). One general shape
`(a + b·L)·g^L + c·L + d·L^p` covers about 20 of 24. Rejected: named cost kinds
(one general kind plus 4-5 single-use ones, each a gadget rebuild the
maintainer installs), and a published price per level (90 × 500 numbers on
the Vault alone; impossible without a max).

**5. A per-level table gets one box over it.** Any N, past the listed rows
too, gives that row's values from the table's formula; the listed rows stay.
Real table: Emperor showdowns, N = 120: health 135e12 × 1.52^119 = 5.88e35,
reward row ((120 - 1) mod 48) + 1 = 24, "20% cheaper Farming Upgrades".
Rejected: a box with one cycle listed, and a typed row inside the table.

**6. Only formula-backed per-level tables get one.** A table of listed game
data with no formula (Dungeon ranks 90, Gaming shell ranks 45, Breeding arena
waves 50) is named in the report as "no formula: the table is the answer".
Rejected: a lookup box on every per-level table.

**7. A computed cost is written as its column is.** Each line takes the
number template its field already uses (the guide's Numbers; W25 decision 4):
a price the game draws in full (`ReefCost`'s commas) stays in full; otherwise
the ladder, with the exact figure in the hover (W25 decision 6).

**Out of this task:** Upgrade Vault's extra levels (`extraLevels`, "+1 more per
level past level 25, 50, 100") are not in the row's `{1 per level}` fill, so
its level box gives 100 at level 100 where the card's text adds more. A bonus
fill is W24's (fill every bonus to the per-level standard); reported to W24,
not changed here.

**8. W28 writes the per-level fills the seven unfilled upgrade tables lack**
(Arcade, Royal Armory, Spelunking, Dungeon Items, Zenith Market, Research's
grid, Clamworks), through `Module:PerLevel` in their own modules, then their
cost lines. None of the seven is in W24's change; W24 is told, so its sweep
skips them. Arcade is the curve draft. Real rows, measured: Arcade Base Damage
(`add`, x1 1) at level 50 gives +50, next level 317, spent 7,359, to max
25,098 (`ArcadeCost`, before the Gold Ball Stamp); Total Accuracy (`decay`, 60,
100) at 50 gives +20%. Rejected: filing the fills to W24 and waiting, and cost
lines with the bonus left as text.

**9. W28 adds rules facts for the cost branches it publishes** (the
maintainer, 2026-10-04): one `rules_fact` per branch in
`core/extract/table_rules.py`, as `ARCADE_COST`, and each subject's cost formula
is tested against the game's rule at three levels. Rejected: transcriptions
checked by hand, and the facts as a task of their own.

**10. Arcade's cost lines sit under its Effect.** At 375 px the five-column
table is 673 px wide and the Cost column is off-screen; the lines move into
the Effect cell under the bonus, and the Cost column keeps Cost to Max. The
table stays a table for the rotation filter. Rejected: five columns scrolling
sideways, and upgrade cards (they lose the filter).

**11. The eight subjects in W24's change wait for W24's merge** (Wind Walker,
Sushi Station, Jelly, Legend Talents, Minehead, Coral Reef, Caverns, Cooking):
the other kinds publish first, and these are built on W24's code and the live
modules once it is on `main`. Rejected: drafting on live now with the order
agreed per publish.

**12. The first publish is the three drafts**: gadget build installed by the
maintainer, then `Module:GameTable`, the Upgrade Vault, Arcade and Bosses data
pages and modules, then purge and measure; each write with its own go. The
other upgrade tables are the next kind.

**13. The first kind is published (the maintainer's go, 2026-10-04).** Gadget
build 3105392b installed by the maintainer (`MediaWiki:Gadget-GameCalculator.js`
101066, byte-identical). `Module:UpgradeVault/data.json` 101067,
`Module:Arcade/data.json` 101068, `Module:Bosses/data.json` 101069 (only the
new fields changed, parsed values compared to 1e-12; the wiki stores two
showdown healths as integers), `Module:GameTable` 101070 (on W25's 101065),
`Module:UpgradeVault` 101071, `Module:Arcade` 101072, `Module:Bosses` 101073,
each on its read revision and read back identical. 28 pages purged; the 15
articles render with 0 errors: Upgrade Vault 90 boxes and 270 cost lines,
Arcade 73 boxes, 73 fills and 219 cost lines, the Emperor's box and "The first
96 showdowns". Live, logged out: the figures equal the sandbox's and the
game's at three levels each. Arcade's Tab 1 Talent Pt fills from the
`intervalAdd` kind (W24's `Module:PerLevel` 101060). All 2,762 articles using
`Module:GameTable` render without a module error after the publish.

**14. The second kind is published (the maintainer's go, 2026-10-04).** Data
pages patched on live, each gaining `costFormula` only (Bubba also
`maxLevel`; Atom Collider's `totalCost` takes the game's floored sum on 8
atoms): Grimoire 101210, Tesseract 101211, Summoning 101212, Orion 101213,
Poppy 101214, Bubba 101215, AtomCollider 101216, SaltLick 101217. Modules on
their read revisions, read back identical: `Module:GameTable` 101218 (a unit
after each cost), Grimoire 101219, Tesseract 101220, Summoning 101221, Orion
101222, Poppy 101223, Bubba 101224, AtomCollider 101225, SaltLick 101226.
The eight articles render with 0 errors: 279 boxes, 676 cost lines. Each
formula equals the game's rule at three levels (Salt Lick's screen code as
read); the sandbox's figures equal the formulas logged out at 1280 and 375 px.
A data page is patched rather than regenerated: `Module:Summoning/data.json`
holds 116 battles live where the code builds 114 (stone 7), which is not
W28's to publish.
All 2,762 articles using `Module:GameTable` render without a module error after
the second publish too.

**15. Clamworks prices read a page-wide Promotion box** (the maintainer,
2026-10-04). Every Clamworks price but PEARL VALUE's depends on the player's
promotion (`Clam_PearlUpgReq` = 20 × (10 + 3 × promotion)^(t − 1)); one page
field (W25 decision 18) holds it, and each cost formula reads it as well as
`L`. The formula language gains named page inputs besides `L`. Rejected: costs
at promotion 0, and no costs for Clamworks.

**16. Dungeon Items get a box inside each item box.** They are drawn as one
`{{RNGItem}}` per item, not a table: `Module:DungeonItems` passes the bonus as
a `Module:PerLevel` fill (base + per × (level − 1)) and the cost lines inside
the box's description, both driven by the fill's own level box (W25 decision
26). `Template:RNGItem` is not edited. Rejected: leaving them out.

**17. A row whose value starts at level 1 gets a box with a minimum of 1.**
Worship's prayers are worth v × max(1, 1 + (L − 1) / 10); the box starts at 1,
so the curve (v + v/10 per level from 1) and the game agree wherever the box
allows. `Module:GameTable` takes a row's `minLevel`. Rejected: a box from 0
with a note.

**18. The third kind is published (the maintainer's go, 2026-10-04).** Data
pages patched on live with `costFormula`: RoyalArmory 101257 (1.22),
Spelunking 101258 (stays on 1.21: its formulas are built from 1.21's rows and
equal 1.21's `ShopUpgCost`; rows matched on the name and the cost inputs, the
text the code now splits differently left as live), ZenithMarket 101259.
Modules on their read revisions, read back identical: `Module:GameTable`
101260 (a row's `minLevel`), RoyalArmory 101261, Spelunking 101262,
ZenithMarket 101263, Clamworks 101264, Classes 101265, Tasks 101266, Worship
101267. 18 articles purged and rendered: 0 errors, 329 level boxes, 545 cost
lines. The hand-written per-level text of Classes, Spelunking, Tasks, Worship
and Clamworks is now `Module:PerLevel`'s (the brief's hand-over from W25);
Caverns' waits on W24. A fill passed to a template is named `1=`: its span's
attributes hold `=`.

**19. The fourth kind is published (the maintainer's go, 2026-10-04).** Data
pages patched on live with `costFormula`: Clamworks 101276, DungeonItems
101277. Modules on their read revisions, read back identical:
`Module:GameTable` 101278 (`pageInput`, a page field every table reads by
name; `levelGroup`, a level box with what it drives outside a table; `costs`'
`from`, below which levels are had without buying and cost nothing in what is
spent), Clamworks 101279 (a Promotion box over the upgrades), DungeonItems
101280 (each item's value through `Module:PerLevel` with its own box from 1
and cost lines in its infobox). 7 articles purged: 0 errors, 106 boxes, 306
cost lines. All 2,766 `Module:GameTable` articles rendered without a module
error after the third publish. Rules found: a category inside a portable
infobox's data is dropped (the module adds the gadget's once outside); an
expanded `<infobox>` reads no parameters, so a sandbox page keeps an infobox
template's calls.

## 20. Palette: bonus and level-up chance at a level (the maintainer, 2026-10-05)

A Palette colour has no cost; the game levels it up by chance. Each colour's
card gets a level box, centred above its name. The box gives the colour's
bonus, filled from its curve (`curve`, Module:PerLevel), and its level-up
chance at that level as "1 in N". That chance is `levelUpFormula`, base × scale^L,
before Palette Luck, and matches the game's `LVupChance` for all 37 colours at
levels 0, 9 and 60. A card's body is drawn twice, on the board and in the phone
key. The key's copy of a level group gets its own box name (`keylvl…`), so no
field id is drawn twice. `costs` takes `lines` (which lines, by label) and
`prefix` (before each figure).

## 21. Wiki text names no task (the maintainer, 2026-10-05)

Edit summaries read "Calculators: …". Sandbox pages sit under
`User:BigCoight/sandbox/Calculators/`. The gadget header names no repository
path or task (build b5a19348).
