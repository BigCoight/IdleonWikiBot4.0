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

## The maintainer's answers, 2026-10-05

**1. Lists by name and by stat.** `{{BonusModifiers|bonuses=A, B}}` and
`{{BonusModifiers|stat=Mining Efficiency}}` both draw. A stat list is every
bonus the repository finds feeding that stat. Rejected: names only (the
recommendation; the per-stat list would have lived only in the check report).

**2. One `Data:Bonuses` page.** One `{{Bonus|<name>|icon=|category=|text=}}`
line per bonus, read through `Module:Notes`. About 180 KB. A bonus listed in
several areas has one text. Rejected: a page per area.

**3. Seed the most common wording; list every conflict.** A tie takes the
longest. Every conflict is listed for the maintainer; a disagreement on a
number (Printer Sampling, +0.075%/Max 17.5% against +0.1%/Max 10%) is
reported separately against the game.

**4. Unique names with a qualifier in the wiki's style.** "Dwarven Supplies
(Bonus 1)", "Bonus Ballot (Mining)", "Purrmep (Major)". Each entry also
carries its game key (seeded by the bot), which the check uses to tie it to
the repository.

**5. The tabber stays; the new template comes first.** `Template:BonusModifiers`
and `Module:Bonuses` are built and published first, then the pages are
rewritten to call them. The maintainer would drop the tabber if there were
another way; offered sections (all expanded, or others collapsed), the
answer was to keep it. So `Template:Skillingbonus` keeps its tabber and its
subpages, and each `Skillingbonus/head` table becomes a `{{BonusModifiers}}`
call.

**6. A per-page change is a note on `Data:<Article> Notes`**, the page being
read: `{{TableNote|<list title>|<bonus name>|text=…}}`. `/General`'s list on
Mining reads `Data:Mining Notes`. A missing notes page is created only with a
go.

**7. Cards, per the guide's rule.** An article may still pass `|style=table`.

**8. The stat set is the 379 rules where two or more bonus sources meet.**
Rejected: the 139 rules on the stat pages (misses Sigil Speed, Boat Speed,
Artifact Chance, Bucket Fill Rate), and a hand map of the wiki's tables.

**9. `stat=` takes a readable name** ("Mining Efficiency", "Sigil Speed"),
mapped to the game's rule in a hand-written override file, one line per stat.
An unknown name draws an error.

**10. A bonus a stat list reaches with no `Data:Bonuses` text** is drawn from
the repository: the game's name and its own effect text, marked as having no
wiki text yet. Unlabelled terms (`CalcTalentMAP[43]`, `ExtraMinEff`,
`OptionsListAccount[180]`, `[422]`) are left out and go to
`reports/questions-for-the-developer.md`.

**11. Drop Rate's three hand-written tables (35 rows) are in scope.** They do
not use `Skillingbonus`; the maintainer answered "You can do it", so they
move to `{{BonusModifiers}}` in this task.

## Revised, 2026-10-05: rows come from the game

The maintainer: "We should rely minimally on the notes page. Most should come
from the game code." This replaces answers 2, 3, 4 and 10 above where they
differ; 1, 5, 6, 7, 8, 9 and 11 stand.

**12. Every row is drawn from the repository.** Name, picture, category (the
source system, linked) and the game's effect text, with `{N per level}` where
the repository has the curve. Today's wiki texts are **not** seeded.

**13. `Data:Bonuses` holds only the exceptions**: a row the formulas do not
reach (Big Pick, an active skill; a group row the wiki keeps), written whole
there. It is small, not the 180 KB page of answer 2. A per-page change stays
a `TableNote` on `Data:<Article> Notes` (answer 6), used rarely. The wording
question (answer 3) no longer arises for game rows; the Printer Sampling
disagreement is settled by the game's own figure.

**14. `bonuses=` takes the game's display name**, with a qualifier the bot
derives from the game where one source holds several bonuses: the box bonus
number ("Utilitarian Capsule (Bonus 3)"), the ballot's stat ("Bonus Ballot
(Mining Efficiency)"), a god's Major or Minor. An unknown name draws an error
row naming the nearest game names. Rejected: repository keys.

**15. A stat list draws every bonus the repository reaches**, the game's text
for each; there is no "no wiki text yet" marker (answer 10), since the game's
text is the text. Unlabelled terms still go to the developer list.

## The repository design, signed off 2026-10-05

**16. Terms come from the bundle through a code fact** (`stat_formulas`),
parsed with tree-sitter, as every rules fact is. Rejected: reading the
rewritten `_rules.json` export, which no repository reads.

**17. The build, in order:**

1. Code fact `stat_formulas`: every branch of the stat blocks.
2. `core/bonuses/terms.py`: an expression's terms (a `_customBlock_` call with
   literal arguments, a `DNSM` table read, a save read), and recursion from
   one stat into another.
3. `overrides/names/bonus_terms.toml`: per call or table, the repository and
   field its key indexes, with evidence. Keys the game sets in code (star
   signs, vials, golden food) get code facts of their own.
4. `StatBonusRepo`: one row per stat (the 379 rules), its readable name from
   `overrides/names/stat_names.toml`, its grants (repository, key, effect
   slot, term, the chain of stats it came through) and its unresolved terms
   with why.
5. `core/bonuses/match.py`, `statements.py`, `text.py` and
   `bonus_topics.toml` go; `marks.py` and `bonus_fields.toml` stay
   (`bonus_fields` picks a row's effect-text field).
6. `reports/bonuses.md`: coverage both ways against the 1,129 wiki rows.
7. `core/wiki/subjects/bonuses.py` writes `Module:Bonuses/data.json`; then
   `Module:Bonuses`, `Template:BonusModifiers` and `Data:Bonuses`, each with
   its go.

## The lists, 2026-10-05

**18. A list with a stat is drawn by stat; wiki-only rows are notes.** Each
`Skillingbonus` list whose heading corresponds to a stat (89 of 103) becomes
`{{BonusModifiers|title=…|stat=…}}`: every bonus the game's formula reads. A row
the formulas do not reach (Big Pick, an active skill) is a `TableNote` on the
page's notes page naming a bonus the list lacks, which `Module:Bonuses` adds at
the list's end with the note's `name`, `system` and `text`. `Data:Bonuses` and
`Template:Bonus` (answer 13) are dropped: notes do the same job on the page
that needs it. Rejected: the same rows by name; stat lists that drop wiki-only
rows.

**19. Sandbox, 2026-10-05.** `User:BigCoight/sandbox/Bonuses` (rev 101424):
Glimbo's three rows by name, Mining Power & Efficiency by stat as cards and as
a table. Parsed: 0 errors, 0 leaked braces, 44 cards, 42 table rows. At
1440 px: content 876 px, three cards a row at 287 px, nothing overflowing. At
375 px: one card a row at 361 px, no clipped name, no sideways scroll; the table
form is 473 px inside the skin's scrolling wrapper.

### The check, both ways (1.22, live wiki 2026-10-05)

- 1,094 rows: 590 match a bonus by name, 50 more by name and the list's stat,
  27 are ambiguous, 427 match none.
- 546 matched rows are read by their list's stat formula; 1,100 bonuses the
  formulas read are named by no list of that stat (Mining Power & Efficiency
  misses 23, among them 13 tools, Skill Strengthen, Copper Set, the Mining
  ballot and the Bravery Monument; Drop Rate misses 146).
- On the wiki and not in the formula: Drop Rate's Silkrode Motherboard, Omega
  Nanochip, Omega Motherboard, Science Highlighter and Measurement 16.

**20. Published, 2026-10-05, with the maintainer's go:** `Module:Bonuses/data.json`
(rev 101430, 1.22, parses equal to the local build: 3,770 bonuses, 146 stats),
`Module:Bonuses` (101431), `Template:BonusModifiers` (101432). Rendered live on
Mining: Glimbo 3 cards, Mining Power & Efficiency by stat 41, Drop Rate 163;
0 errors, 0 leaked braces; an unknown stat and name each draw their error row.

**21. Wiki-only rows get another pass through the game code first;** what the
code still does not reach becomes a note, word for word.

**22. Lists on `Template:Skillingbonus` subpages share one notes page,**
`Data:Skilling Bonus Notes`, named with `notes=`; an article drawing its own
lists (Coins, Drop Rate, Coral Reef, Crystal Monster, Glimbo's Swap Meet,
3D Printer) keeps `Data:<Article> Notes`. Rejected: each article's own notes
page, which would repeat a /General row on ten pages.

**23. Bonus lists draw as a table by default** (the maintainer, 2026-10-05):
cards look well, but a list of bonuses reads better as rows, and a long text with
a per-level formula takes less room in a cell than on a card; most other tables
stay cards. `style=cards` draws cards. Published with the go: `Module:Bonuses`
rev 101439, `Template:BonusModifiers` rev 101440; Mining by stat draws 42 table
rows, Glimbo with `style=cards` 3 cards, 0 errors.

**24. A picture reaches a bonus in every list.** The bot links the wiki's existing
picture for each bonus where the game has one, found by SHA-1 among the wiki's
files and never uploaded without a go. For the rest, one shared page,
`Data:Bonus Notes`, keyed by bonus name with the table `all`, sets a picture or
text for every list at once. A row is drawn from the page's own notes first,
then `Data:Bonus Notes`, then the game data. Rejected: shared page only; per page
only.

**25. A stat's two halves are told apart by the formula** (the maintainer:
"split by formula, but do it now"). A grant is `percent` when its term sits
inside a `1 + (…)/100` factor of the stat's formula; `{{BonusModifiers|part=flat}}`
and `part=percent` draw each half. On 1.22, AGI is 28 flat and 40 percent
(Agile Stamp and the Base AGI cards against Adaptation Revelation and the % AGI
gear), matching the wiki's General and Percentage tables. Read from the
arithmetic, never from a "%" in a text.

**26. A page that lists one stat in sections cuts it by system.** Drop Rate's five
tables become the Drop Rate list with `system=` per section (Alchemy, Talents,
Laboratory, Equipment) and `except=` for Misc, the systems its other sections
and its Cards and Obols tables draw left out. Its Cards, Obols and Trophies
tables already draw from game data and stay.

**27. A list shows a Notes column only where a note on it sets one**, so the
editors' remarks on a game row ("From Gem Shop Pack") are carried as notes.

**28. Drafts, 2026-10-05, with the go:** `User:BigCoight/sandbox/Bonus Lists/`
Agility (101445), Mining (101446), Drop Rate (101447), their notes (101444)
and the red/green Changes page (101448). 0 errors, 0 red links on each.

**29. Rows the stat reads through an unnamed rule are its rows.** "Also raised
by" named rule ids (`Breeding.ShinyBonusS`, `Holes2.Cglunko_DR`). A rule with a
name in `stat_names.toml` is a stat of its own and stays on that line by name
(LUK, Glimbo Drop Rate); a rule without one is a piece of the formula, and its
rows join the stat with `via` naming it. Four lookups gained sources (royal
statues, Equinox clouds, jelly obstructions, shiny pets). Drop Rate: 191 grants.

**30. Twins merge.** Rows showing the same name and text (a trophy and its
gallery replica, both read by the formula) are drawn once.

**31. Layouts tried on Drop Rate** (sandbox, `User:BigCoight/sandbox/Bonus
Layouts/`): one row per formula term, by system, by family with light
headings, by family collapsible, summary then detail, icon grid, today's form.
The maintainer: the system headings were too many pink rows; families (11
instead of 49) with light `var(--base-1)` headings answer it. Collapsing is
wanted in one table, each family's rows folding under its heading, all
closed at first: rows are `mw-collapsible mw-collapsed` with their own ids,
the heading carries an `mw-customtoggle-` class per row. Starting collapsed is
the maintainer's call for these lists.

**32. Where a bonus counts is read from the formula, and a place has its own
table.** The maintainer, 2026-10-05: Drop Rate's Cove-only rows go in a table
of their own saying they apply only in The Cove (Cavern 18) and nowhere else;
every stat and source is checked the same way, automatically. Measured on 1.22
(`.claude/scratch/W32/guards.py`, 453 rules): a term is guarded by the left of
an `&&`, the test of a `?:` (negated on the else side) or of an `if`. The place
guards found: `Dungon()` against -1 (12 rules: Drop Rate, STR, AGI, WIS, LUK,
Defence, Max HP, Max MP, Movement Speed, Crit Chance, Crit Damage, food
healing); `CurrentMap==216` with `Holes[0][player]==17` (Drop Rate, Fighting
AFK Gains, Multikill and its base: The Cove); `CurrentMap` ranges in steps of
50 (Kill Per Kill, one bonus per world); `CurrentMap==306` (Fighting AFK
Gains, The Clamworks). A place **replaces** the stat where the guarded code
writes the stat's value without reading it (The Cove's
`Holes2("Cglunko_DR")` is built from Cove upgrades alone; a dungeon's is
`1+(LUK+DungeonStat("DropRarity"))/100`), and **adds** otherwise. The main
table's caption names the places that replace it. Done in this task; the
article rollout waits for it.

**33. Every list whose formula has a dungeon branch gets an "in dungeons"
table**, the dungeon's own upgrade with a line saying the rest do not apply.

**34. Targets are worded "Only against bosses"** for a term guarded by the
monster's `SpecialType` holding `a` (109 monsters: world bosses and their
variants, event bosses, Glunko, forges, souls, some fishing and cavern
monsters; the guarded terms are the game's `DamageMultipliers("Boss")`,
`BossDmg` stamp, `StarSigns.BossDamage`, vault upgrade 22). Worship mobs and
bug nests are worded the same way. On 1.22 no named stat holds a target guard:
Damage (`DamageDealed.Max`) has none, and the boss multipliers sit in the
per-hit `CreateDmgPixel`. Detection is general; a boss-damage list is offered
separately.

**35. Place names come from the game.** A map by `MapRepo`'s display name; a
world by the map number in blocks of 50 (the game's own `floor(CurrentMap/50)`
in the shrine rule); dungeons as the game's dungeon state. The Cove is cavern
index 17: the game holds no cavern-name list, and the name rests on the
per-cavern rows (`HolesInfo[69][17]` "upgrades each day in The Cove", Cove
upgrades "Drop Rate here in The Cove"), recorded as a naming override with
that evidence.

**36. A list's curve comes from one source in the bot.** The maintainer,
2026-10-05: the data must not be repeated. Bonuses data takes each row's curve
from the same repository field, or the same fill repository, that the
system's own page uses: one code path, nothing typed twice. Measured on 1.22:
981 listed rows carry a `{`, `}` or `$` and no curve. About 455 have the curve
on their own row (23 systems, Prayers, Meals, Shiny Pets, Family Bonuses…),
about 113 in a fill repository (Compass, Legend Talents, Minehead, Fountain),
and about 413 hold none yet (achievements, artifacts, companions…; each
checked against the code that fills the mark).

**37. Places that add share one table, a section per place.** Kill Per Kill's
seven one-row tables become one table under the main list, a heading per
place (the world's icon), closed at first. Places that replace the stat keep
a table of their own.

**38. Each repository row holds its bonus curve.** The maintainer,
2026-10-05 (brief, "the curves belong to the repositories"): a system's model
gains `bonus_curve` (and `second_curve` where its text has a `}` of its own), a
`LevelCurve` the repository builds from the game's formula columns or the fill
repository beside it. `LevelCurve` gains the game's `intervalAdd`, `add` with an
x2, and `reduce`. The bonus list and the system's own page read the one field;
the bonus subject's own rules and `curve` paths go.

**39. Module:PerLevel spells the two new scalings out:** `add` with an x2 as
`{1 × level + 0.02 × level × (level + 1) ÷ 2}`, `reduce` as `{600 − 2 per
level}`, each with a level box; the gadget computes `x1·L + x2·L(L+1)/2` and
`x1 − x2·L` (a build the maintainer installs).

**40. The systems' own pages: audit first, then sets.** Code first; then a
report of every system's own page (does it draw the per-level value, and its
value at three levels against the bonus list); then sandbox drafts as template
calls, published in sets, each with the maintainer's go.

**41. Cards fill their effect, and keep the star columns.** The maintainer,
2026-10-05: the Cards page's effect reads `+{5 per tier}% Total Drop Rate` with
a tier box, from `Card.bonus_curve`; the Base and star columns stay.

**42. Stamps get a table of their own on the Stamps page.** A new
`Module:Stamps` draws each category's stamps from the stamp repository: the
bonus per level with a level box, and the source, in place of the page's
`{{ItemTable}}` calls. The shared item templates are left alone.

**43. Divinity's gods are drawn from the game.** The maintainer, 2026-10-05:
a `Module:Divinity` gods table replaces the hand-written `Template:Divines/row`
rows: the major bonus, the minor link bonus by Divinity level and the blessing
by blessing level, each with a box, from `DivinityGod`'s curves. The notes
under the table stay.

**44. The Emperor's rewards by times won.** A small table under the showdowns:
each reward with a box for times won, filled from `EmperorBonus.bonus_curve`.

**45. Each shrine's article draws its bonus.** The bonus line in each shrine
article becomes a module call: the game's text filled from
`ConstructionShrine.bonus_curve` with a level box. The rest of the article
stays, and Construction keeps transcluding it.

**46. Dungeons' passive stats are drawn from the game.** A `Module:Dungeons`
table replaces the hand-written maxima: each passive's text filled per level
with a box, and its value at the most level the game allows.
