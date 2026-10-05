# W32: bonus lists by name, from the game's stat formulas

The survey before any code, read-only. Answers are recorded below it as they
come.

## Measured, 2026-10-05 (1.22, live wiki)

### The wiki's lists

- **54 titles** involve `Template:Skillingbonus` (user sandboxes excluded): 26
  subpages besides the template and `/head`, and 28 articles. **32 of them
  hold rows**; the other 22 are articles that only transclude a subpage.
- **1,094 rows in `Skillingbonus/head` tables**, in 103 tables, plus 2 lines
  that are not rows (a "Journeyman Exclusive" divider on Crystal Monster, "Crop
  Value Currently caps at 10000X" on `/Farming`). `/General` writes five of its
  six tables inside `{{#if:}}` with `{{!}}`; a parser that skips `{{!}}` finds
  1,040.
- **Drop Rate has 35 more rows in three hand-written tables of the same shape**
  (Alchemy 1, Talents 9, Equipment 25) that do not use `Skillingbonus/head`.
  With them the total is 1,129; the brief's 1,117 is not reproduced exactly.
- Largest: `/General` 89, `/Construction` 85, `/Mining` 65, `/Breeding` 53,
  `/Cooking` 53, `/Choppin` 51, `/Fishing` 51, Coins 43.
- **Name cells**: file + link 416, `{{ItemDisplay}}` 248, `{{Icons}}` 118,
  `{{TalentIcon}}` 104, bare file 93, `{{AlchemyIcon}}` 78, plain text 36,
  link 1.
- **956 distinct names; 87 appear more than once (225 rows).** Grouped by name
  and category link: 80 groups on more than one row (205 rows), **42 of them
  with more than one wording**. Most of the 42 are *different bonuses under one
  name* (Bonus Ballot: 11 rows, 11 ballots; Utilitarian Capsule: "+% Money"
  and "Printer Sample Size", two of the box's three bonuses; Purrmep: "2x
  Divinity EXP" and "+% Sailing Speed"). About a dozen are one bonus in several
  wordings (Focused Soul 3, Make or Break 2, Elusive Efficiency 2), and one
  disagrees on a number (Printer Sampling: "+0.075% per Level (Max +17.5%)"
  against "+0.1% per Level (Max +10%)").
- **775 of 1,094 rows** match a game row's name in some exported repository
  word for word; the 319 others are generic names (Bonus Ballot, Arcade Bonus,
  Keychains, Skull Shop, merit shops), names with a qualifier ("Taped Up Timber
  (Bonus 1)", "Dwarfo Beardus (Ch-3)"), groups ("Mining Obols"), typos
  ("Consturction Mastery") and two parse leftovers.
- Articles call the template five ways: `{{Skillingbonus|stat=…}}` with
  `noafk`/`noeff`/`nospd`/`noprow`/`nomini`/`exponly`/`excludeall` (Alchemy,
  Catching, Choppin, Construction, Cooking, Fishing, Laboratory, Mining,
  Trapping, Worship), a subpage directly (Breeding, Divinity, Farming,
  Forging, Gaming, Sailing, Sneaking, Summoning, The Gallery), a section of
  `/General` (Skilling Efficiency, which transcludes all of `/General`), and
  `{{Skillingbonus\The Caverns}}` (a backslash title). Coins, Coral Reef,
  Crystal Monster, Drop Rate, Glimbo's Swap Meet and 3D Printer open
  `/head` themselves.

### The formulas

- `_rules.json` holds 1,722 rules. **139** are on the stat pages
  (`SkillStats` 37, `skillstats2` 23, `TotalStats` 15, `AFKgainrates` 10,
  `CauldronStats` 15, `MaxCapacity` 12, 16 `ArbitraryCode` branches, and
  ExpMulti, DropOdds, CritChance, CritDamage, PlayerSpeed, PlayerHPmax,
  PlayerMPmax, PlayerAccTot, DamageDealed Max/Min/Mastery). Their leaves are
  **1,331 distinct terms in 290 families**; the largest: `Talent` 173, bubbles
  87, `EtcBonus` 67, `StampBonus` 60, `CardBonus` 57, star signs 54,
  `Companions` 53, post office 51, `AchieveStatus` 47, `OptionsListAccount`
  (save slots) 33, prayers 32, vault 32.
- **379 rules** have two or more terms from a family that indexes game rows
  (a stamp key, a talent id, a bubble key, an artifact number…): the rules
  where bonuses meet. They include the wiki's non-skill lists: `Labb.SigilBonusSpeed`,
  `Divinity.DivPerHr`, `Sailing.BoatSpeed`, `Sailing.ArtifactChance`,
  `Holes.BucketFillRate`, `WorkbenchStuff.SampleSizeBONUS`, `Breeding.TotalEggCapacity`,
  `CookingR.CookingSPEED`, `Ninja.Stealth`.
- **A term's key is not always in a repository today.** Present: stamps
  (`stampData.effect`, "BaseMinEff"), bubbles (`bonusKey`), post office
  (`bonusKey`), meals (`bonusKey`), talents (id), monuments, ballots, rift
  mastery. Through a game dictionary keyed by the row's text: cards
  (`CardBonus(24)` is `IDforCardBonus["+{% Total Mining Efficiency"]`; Iron
  Ore Card's `bonus` field is 5, its amount), equipment misc stats
  (`EtcBonus("10")`, "% MINING EFFICINCY", on 18 items). Not exported: golden
  food's key (`GoldFoodBonuses("MiningEff")`; the rule's page holds only
  `cache.DNSM.GfoodBonus / 100`), star signs' key (`StarSigns.MiningEff`),
  vials' key (`AlchVials.MinEff`). Unlabelled: `CalcTalentMAP[43]`,
  `ExtraMinEff`, `OptionsListAccount[180]`, `[422]`.

### Coverage both ways, Mining Efficiency

The wiki's "Mining Power & Efficiency" (21 rows) against
`SkillStats.MiningEfficiency` with `TotalStats.Mining_Power`:

- **In both (17):** Brute Efficiency (`Talent` 85), Copper Collector (101),
  Tool Proficiency (103), Iron Ore and Void Ore Cards (`CardBonus` 24), the
  five misc-stat items (`EtcBonus` 10), Golden Peanut, Dwarfo Beardus
  (star sign `MiningEff`), Hearty Diggy (`MinEff`), Stronk Tools (`ToolW`),
  Void Vial, Dwarven Supplies (`MinEffPct`), Cool Diggy Tool and Pickaxe
  Stamps (`BaseMinEff`), Mining Statue (`StatueBonusGiven2`).
- **On the wiki, not in the passive formula (2):** Big Pick (an active
  skill), "Mining Obols" (a group row; obols reach it through `EtcBonus` 10
  and power).
- **In the formula, on no Mining list (8):** Skill Strengthen (`Talent` 142),
  Copper Set (`GetSetBonus`), Rift Skill Mastery "+10% MINING EFFICIENCY",
  Bonus Ballot 7 ("Mining EXP gain and Mining Efficiency"), the Bravery
  Monument's "+{% Mining Efficiency", Helium (atom 1, via Copper Collector),
  and the unlabelled `CalcTalentMAP[43]` and `ExtraMinEff`. Thirteen more
  items carry `EtcBonus` 10 (the pickaxes, two obols) and are not listed.
- The general efficiency terms (`AllBaseSkillEff`, `AllEfficiencies`, 23
  terms) correspond to `/General`'s "Skilling Efficiency" (25 rows).

### The draft

`Module:Bonuses` drafted (scratch) with `T.draw`, rendered through
TemplateSandbox (`action=parse`, nothing saved): Glimbo's three rows as cards,
Mining as cards and as a table: 0 errors, 0 leaked braces; an unknown name
draws an error row. The 375 px and desktop check needs a saved sandbox page.

### Current `StatBonusRepo`

33 topics, 2,075 grants, by word and phrase matching. Imported by
`core/tools/reports/bonuses.py`, `core/wiki/subjects/shared.py`,
`core/wiki/subjects/spelunking/shop.py`, `repos/misc/text_mark_readout_repo.py`
and five test files.
