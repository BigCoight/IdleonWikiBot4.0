# W34 survey: every `T.draw` call against the column kinds

Read-only. Measured 2026-10-06 against the live wiki (`api.php`) and the 1.22
repositories. Scripts in this folder: `fetch_live.py` (modules and `#invoke`s),
`survey.py` + `luascan.py` (calls, columns, cell expressions), `classify.py`,
`needs.py` (needs; hand-read calls in its `OVERRIDE`), `notes_survey.py`,
`draft/` (the Divinity draft).

## Counts, against the brief

| What | Brief | Measured |
|---|---|---|
| Modules requiring `Module:GameTable` (not `/sandbox`) | 74 | 81 (78 call `T.draw`; DungeonItems, Gemshop and PortalRequirements use only its helpers) |
| `T.draw` calls | 240 | 256 (comment lines excluded) |
| `T.cards` boards | — | 5 calls: Cooking.levels, Gaming ×2, Killroy, Research.grid |
| `T.atLevel` / `T.pageInput` / `T.levelGroup` | — | 7 modules / 1 / 6 calls |
| Article `#invoke`s of those modules | — | 585 calls of 274 module/function pairs |
| Subject builders (`BUILDERS`) | 90 | 90 |
| `Data:` pages ending in "Notes" | 59 | 68 (52 hold `TableNote` calls, 8 another note template, 8 are empty) |
| `TableNote` calls | — | 1,891 |
| `T.notes` calls | 95 | 98 occurrences |
| `Template:*Note` stored to Cargo | 13 | 8 store (Companion, Enemy, GemShop, NPC, Quest, Spelunking, Talent, Tome); 5 are read from page text by `Module:Notes` (Caverns, Sailing, SkillMastery, Tasks, TableNote); 1 is not a notes template (InlineNote) |
| Most used `TableNote` fields | crop 330, name 293 | name 628, crop 330, text 243, system 224, id 140, img 130, info 119, note 101, notes 80, type 75 |
| Notes setting a heading or a column order | — | 0 |
| Last editor of the 84 module pages read | — | the bot account on 83; Eleven on `Module:Guilds` (rev 102932) |

## Divinity through a draft generic entry

`draft/divinity.py` declares Divinity's two plain tables; `draft/api.py` (a
draft for this stop, not the framework) publishes them from `DivinityStyleRepo` and
`DivinityOfferingCostRepo`; `draft/table.lua` is a draft `p.table` appended to
the live `Module:GameTable` and rendered through TemplateSandbox (nothing
saved).

| Table | Live `{{#invoke:Divinity|…}}` | Draft `{{#invoke:GameTable|table|Divinity|…}}` | Same HTML | Errors |
|---|---|---|---|---|
| styles | 13,585 bytes | 13,585 bytes | yes | 0 |
| offerings | 80,826 bytes | 80,826 bytes | yes | 0 |

The HTML is byte-identical, so the live page shows what the draft draws.
Measured on `Divinity` in the browser pane: at 375 px the styles are one card
per row (361 px wide) and the offerings number cards, page scroll width 375
(nothing overflows); at 1440 px the styles are three cards across and the
offerings a 607 px table. Screenshots: `divinity-styles-375.jpg`,
`divinity-offerings-375.jpg`, `divinity-styles-1440.jpg`,
`divinity-offerings-1440.jpg` (sent in the session, not committed).

Two facts the draft fixed in the design:

- **The captions are the live titles**, "Styles" and "Sacrifice Costs"
  (`Module:GameTable/titles.json`), not the brief's "Meditation Styles" and
  "Offering Costs": a declared caption replaces the titles entry, and a
  different one is a changed render.
- **Column ids stay the live ones** where a notes page can name them
  (`{{TableNote|styles|Kinesis|level=…}}`): `id="level"` beside the field
  `level_required`.

## The API, as drafted

```python
class Divinity(Subject):
    """Divinity's styles, offerings and gods."""

    styles = Table(
        DivinityStyleRepo, key="name", caption="Styles",
        columns=[
            col.picture("Style", file="Divinity Style {name}.png", size=57),
            col.amount("Level Requirement", "level_required", id="level"),
            col.text("Description", "desc", id="text"),
        ],
    )
    offerings = Table(
        DivinityOfferingCostRepo, key="divines_pleased", caption="Sacrifice Costs", collapsible=True,
        columns=[
            col.number("Divines Pleased Before", "divines_pleased", id="pleased"),
            col.spread("costs", heads="odds", head=lambda odds: f"{odds * 100:g}%", kind=col.amount),
        ],
    )
```

The data page it publishes (first rows):

```json
"_tables": {"styles": {"key": "name", "caption": "Styles", "columns": [
    {"id": "style", "head": "Style", "kind": "picture", "field": "style", "size": 57},
    {"id": "level", "head": "Level Requirement", "kind": "amount", "field": "level_required"},
    {"id": "text", "head": "Description", "kind": "text", "field": "desc"}]}},
"styles": [{"name": "Kinesis", "style": "Divinity Style Kinesis.png", "level_required": 0,
            "desc": "The beginner approach of flailing your arms around! @ Gives 1 Divinity and 1 EXP per hour"}]
```

The article: `{{#invoke:GameTable|table|Divinity|styles}}`.

The Lua: `p.table` reads `_tables[<table>]`, builds the columns (a spread
becomes one column per head), draws each cell with `KINDS[<kind>](value,
column, row)`, and hands the rows to `T.draw` with the declaration's caption,
class and notes. A new kind is one function in `KINDS` and one Python class
registered under the same name.

## What the cells need

95 of 256 calls need only the agreed kinds and options. The other 161 need
one or more of these (a call can need several):

| Need | Calls | What it is | Example (live) |
|---|---|---|---|
| P | 50 | a value worked out in Python: a prefix or suffix, fixed decimals, a range, a duration, a word | Classes.arcaneCrystal: `string.format('%.3fx', one.multiplier)` → `1.001x`; Farming.crops: `duration(14400)` → `4H` |
| G | 34 | group heading rows | Sneaking.weapons: a heading row per hand, with its own column heads |
| L | 29 | a list of values in one cell | Anvil.tab recipe: `1x {{ItemDisplay|Crimson String}}<br>1x {{ItemDisplay|Cue Tape}}` |
| C3 | 29 | a text whose marks are filled from other fields, or with a line under it | Orion.bonuses: `+{% Class XP` with `{` = `T.amount(5)` → `+5% Class XP` |
| C1 | 26 | a quantity with its item or unit picture in one cell | Dungeon.summonItems: `T.amount(part.count) .. 'x {{ItemDisplay|' .. part.item .. '}}'` |
| T | 18 | another wiki template or parser function in a cell | Classes.family: `{{ClassIcon|Warrior|size=38}}` |
| X | 14 | stays Lua: Cargo, an editors' row template, a page's machinery | ItemUsedIn.render, Summoning.battles (`T.templateCells`), QuestItems (Cargo) |
| R | 12 | entries side by side (`perRow`) | Classes.breakpoints, Caverns.villagerExp |
| N | 12 | a note field used as data, or a cell filled from notes | AtomCollider: `note.file` names the picture; Caverns.justiceCases: cells from notes |
| C4 | 10 | a picture with its name or a link in one cell | Classes.masters: `[[File:Death Bringer.png|32px|link=]] [[Death Bringer]]` |
| C2 | 8 | a text with its cost lines in the same cell | Orion.upgrades: effect text, then `T.costs({ formula = '5 * L * pow(1.1, L)' })` |
| S | 4 | rows or columns worked out from the article's arguments | Alchemy.shopCosts (`count=`, `group=`), Caverns.grid |

The calls under each need: `need_lists.txt`; every call: the appendix below.

## Modules

| Outcome | Modules |
|---|---|
| Every table in the agreed kinds, nothing else (8) | Beanstalk, BonusBallot, Equinox, Islands, MultiMeritocracy, Obols, Stamps, ZenithMarket |
| Declarable once the needs above are covered (54) | Anvil, AtomCollider, BigFish, BirthdayCard, Breeding, Bubba, Button, CardPack, Clamworks, Classes, Colosseum, Construction, Cooking, CoralReef, Divinity, Dungeon, Dungeons, EventShop, Events, Forging, Gallery, Gaming, Grimoire, Guilds, JellyOperator, Killroy, Laboratory, LegendTalents, LimitedSpecials, Mechanics, Minehead, Minigames, Orion, Poppy, PostOffice, RandomEvents, Research, RoyalArmory, RoyalGuardian, SailingShips, SaltLick, SetBonuses, SkillMastery, Sneaking, StarSigns, SushiStation, Tasks, Tesseract, TheRift, Tome, UpgradeVault, WeeklyBattles, WindWalker, Worship |
| Keep some Lua (16) | Alchemy (shopCosts: rows from `count=`), Arcade, Bosses, Skilling, Spelunking (Cargo), Bestiary, Bonuses, CardTable, Enemy, ItemTable, ItemUsedIn, QuestItems, SetTable (page machinery and Cargo), Caverns (grid and drawn: built from arguments), Farming (marketCalc: the editors' `FarmUpg`), Summoning (battles: the editors' row template) |

Boards and boxes outside `T.draw`: Cooking, Gaming, Killroy and Research draw
`T.cards`; Bosses, Classes, Cooking, Gaming, JellyOperator, Killroy and
PostOffice draw a `T.atLevel` box; Clamworks a `T.pageInput`.

15 subjects publish a data page and draw no `T.draw` table: Area, Companion,
Glyphs, Item, ItemExtras, ItemRecipe, ItemSource, ItemUses, NPC, NPCDialogue,
Quest, Talent, TalentTab, Trapping, Worlds.

## Notes

- `TableNote` (52 pages, 1,891 calls) is read by `Module:Notes` from page text.
- The 8 Cargo-stored note templates and their readers (exact name matches):
  TalentNotes (Module:Talent, Template:TalentTable/row), TomeNotes
  (Template:TomeTable/row), GemShopNotes (Template:GemShopTable/row),
  SpelunkingNotes (Template:SpelunkingTable/Row, SpelunkingBossTable/Row),
  CompanionNotes (Template:CompanionTable/row, /image, /price), EnemyNotes
  (Module:Area, Module:Enemy), NPCNotes (Module:NPC, Template:NPCInfobox/Box,
  Template:QuestNote), QuestNotes (Template:NPCQuestTable/Row). NPCNote sits on
  73 pages and QuestNote on 48; the other six on one `Data:` page each.
- 8 notes pages are empty: Clamworks, Jelly Operator, Legend Talents, NPCNotes,
  Research, Salt Lick, Wind Walker, Zenith Market.

## Appendix: every call

Labels are the scanner's; the needs column is after the hand reading.

| Module | Function | Table | Line | Needs | Columns (id = kind) |
|---|---|---|---|---|---|
| Alchemy | charge | charge | 98 | R | unlocked = exact; need = amount |
| Alchemy | shop | shop' .. which | 127 | L, N | image = picture; name = name; text = text; cost = UNCOVERED:lua logic; note = UNREAD |
| Alchemy | shopCosts | costs | 179 | L, S | number = exact; cost = UNCOVERED:template ? |
| Alchemy | shopCosts | costs | 186 | L, S | number = exact; cost = UNCOVERED:template ?; total = UNCOVERED:template ?; average = UNCOVERED:template ? |
| Alchemy | shopOdds | odds | 202 | — | image = picture; name = link; chance = chance |
| Alchemy | vials | vials | 231 | — | name = name; item = item; score = exact; liquid = item; text = text+perLevel |
| Alchemy | vialLevels | vialLevels | 252 | N | level = exact; color = exact+picture; material = amount; liquid = amount; totalMaterial = amount; totalLiquid = amount |
| Alchemy | sigils | sigils | 278 | C3, L, T | name = item+name; effect = list of text; costs = list of amount |
| Alchemy | gift | gift | 342 | L, N, P | type = field; name = list of item; chance = chance; condition = chance+item; note = UNREAD |
| Alchemy | quickLook |  | 465 | L | icon = picture; name = field; materials = UNCOVERED:lua logic; effect = exact |
| Alchemy | chart | chart | 532 | C3 | icon = picture; name = field; effect = perLevel+exact; 'lv' .. level = spread of amount |
| Anvil | tab | tab' .. string.format('%d', n) | 233 | C1, L, T | item = item; craft = exact; exp = amount; level = exact; recipe = list of item+amount; from = chance+item+exact+link+tooltip |
| Arcade | shop | shop | 153 | P | icon = exact+picture; bonus = exact; most = exact; cost = exact |
| Arcade | all | all | 216 | P, T | bonus = item+exact; effect = costs+exact; most = exact; cost = exact; buying = UNCOVERED:lua logic |
| Arcade | buckets | bucket' .. bucket.tier | 253 | C1 | amount = perLevel+amount+exact; reward = item+picture; chance = chance |
| Arcade | odds | odds | 290 | — | reward = picture; chance = chance |
| Arcade | costs | costs | 322 | L, P | name = list of exact; full = exact; reduced = exact |
| AtomCollider | atoms | atoms | 63 | C1, G, N | image = picture+link; name = field; effect = text+perLevel; cost = costs+item |
| Beanstalk | foods | foods | 35 | — | place = exact; food = item; effect = amount+exact |
| Beanstalk | bonuses | bonuses | 58 | — | 'tier' .. at = spread of amount |
| Bestiary | table | spec.key | 305 | X | (built from arguments) |
| BigFish | advice |  | 45 | C3 | name = field; info = text+perLevel+exact |
| BirthdayCard | drops | drops | 24 | C1 | item = item+amount; chance = chance |
| BonusBallot | bonuses | bonuses | 23 | — | image = picture; buff = text+perLevel; type = field |
| Bonuses | list | name | 318 | G, X | name = item+picture; system = link; text = text+perLevel+item+amount+picture+link; note = spread of UNREAD; note = spread of UNREAD |
| Bonuses | list | name | 327 | G, X | (built from arguments) |
| Bosses | spawns | spawns | 293 | — | spawns = amount+exact; days = amount+exact; per = amount+exact |
| Bosses | rewards | rewards | 315 | — | reward = text+perLevel; often = exact |
| Bosses | showdowns | showdowns | 337 | — | showdown = amount+exact; health = amount+exact; reward = text+perLevel |
| Breeding | genetics | genetics | 48 | — | genetic = item; type = field; cooldown = amount; effects = text |
| Breeding | territories | territories | 65 | L | territory = field; group = field; health = amount; enemies = UNCOVERED:lua logic |
| Breeding | spices | spices | 83 | — | territory = field; forage = amount; spice = picture |
| Breeding | arena | arena | 98 | — | rounds = amount; reward = name |
| Breeding | mobs | mobs | 139 | — | name = field; normal = picture; shiny = picture; gene = item; amount = field; what = field; from = field |
| Breeding | upgrades | upgrades | 215 | C1, C2 | level = amount; name = picture; max = amount; costs = amount+picture; description = costs+text |
| Breeding | eggs | eggs | 238 | C4, P | rarity = exact+picture; exp = UNCOVERED:lua logic; power = exact; nextPet = exact; rankUp = chance |
| Breeding | hearts | hearts | 252 | P | image = exact+picture; heart = exact; multi = UNCOVERED:lua logic; breedability = amount |
| Breeding | shinyLevels | shinyLevels | 262 | R | level = exact; days = amount |
| Breeding | arenaWaves | arenaWaves | 279 | G, L, P | wave = exact; enemies = UNCOVERED:lua logic; hp1 = UNREAD; hp2 = UNREAD; hp3 = UNREAD; hp4 = UNREAD |
| Bubba | upgrades | upgrades | 65 | C2, C3 | image = picture; name = field; effect = costs+text |
| Bubba | gifts | gifts | 81 | — | image = picture; name = field; description = text |
| Bubba | bonuses | bonuses | 95 | — | image = picture; bonus = text |
| Bubba | megaflesh | megaflesh | 122 | — | image = picture; name = name; description = text |
| Button | presses | presses | 55 | C3, P | press = exact; task = amount+text; bonus = amount |
| CardPack | odds | name | 66 | L, N | card = item; rate = chance; given = list of amount; note = spread of UNREAD |
| CardPack | sets | sets | 125 | N, P | image = UNREAD; set = UNREAD; 'pack' .. at = spread of chance |
| CardPack | bosses | bosses | 163 | — | card = item; 'pack' .. at = spread of chance |
| CardTable | render | cards | 158 | X | name = link; img = picture; effect = text+perLevel; star0 = UNREAD; 'star' .. at = spread of UNCOVERED:lua logic; tiers = spread of list of amount; chance = spread of chance |
| Caverns | villagerExp | villagerExp | 87 | R | level = exact; exp = amount |
| Caverns | layers | layers | 111 | R | layer = exact; eff = amount; needs = amount |
| Caverns | grid | frame.args.grid | 139 | R, S | (built from arguments) |
| Caverns | drawn | drawn | 434 | G, S | (built from arguments) |
| Caverns | monumentRewards | one.name:lower() .. 'Rewards | 625 | C1, G, N, P | bonus = perLevel+exact+picture; type = field; wave = UNCOVERED:lua logic; scale = field; cap = exact |
| Caverns | lampWishes | lampWishes | 732 | — | image = picture; name = field; unlock = amount; buff = text+perLevel; cost = perLevel; notes = field |
| Caverns | rupies | rupies | 757 | G, P | rupie = UNCOVERED:lua logic; needs = amount |
| Caverns | collectibles | collectibles | 791 | C4, G | name = exact+picture; bonus = perLevel+exact; page = amount |
| Caverns | bellActions | bellActions | 879 | — | action = picture; text = field |
| Caverns | justiceCases | justiceCases | 942 | G, N | text = exact; approve = exact+picture; reject = exact+picture; note = exact |
| Caverns | gambitChallenges | gambitChallenges | 961 | — | name = field; description = exact; challenge = exact |
| Clamworks | promotions | promotions | 46 | P | level = exact; effect = text |
| Clamworks | upgrades | upgrades | 99 | C2, C3 | name = name; effect = costs+text |
| Classes | family | family | 58 | C3, T | class = UNCOVERED:template ClassIcon; bonus = text+perLevel+exact; from = exact |
| Classes | breakpoints | breakpoints | 76 | R | points = exact; level = amount |
| Classes | arcaneCrystal | arcaneCrystal | 93 | P | bonus = UNCOVERED:lua logic; diff = amount; total = amount |
| Classes | masters | masters | 107 | C4 | class = picture+link; voice = text; task = field; notes = field |
| Colosseum | waves | enemies | 77 | C1, L | wave = exact; enemy1 = amount+exact+picture; enemy2 = UNREAD; enemy3 = UNREAD; enemy4 = UNREAD |
| Colosseum | thresholds | chests | 104 | N, P | chest = link; score = amount; reward = exact+link |
| Construction | flags |  | 44 | G | (built from arguments) |
| Construction | tinyFlags |  | 61 | G | (built from arguments) |
| Construction | tinyCogs |  | 81 | P | tier = exact; chance = chance; 'k' .. at = spread of UNCOVERED:lua logic |
| Construction | jewelCogs |  | 98 | — | type = picture; chance = chance; better = chance; boost = amount |
| Construction | basicCogs | basicCogs | 145 | P | type = UNCOVERED:lua logic; 't' .. at = spread of UNCOVERED:lua logic |
| Construction | boostCogs | boostCogs | 170 | C1 | 't' .. at = spread of amount+picture; area = spread of picture |
| Construction | boostBonuses | boostBonuses | 194 | L | type = field; chance = UNCOVERED:lua logic; strength = UNCOVERED:lua logic |
| Construction | refineryRanks | refineryRanks | 208 | — | rank = exact; cost = amount; cycle = amount; cap = amount; cycles = amount; efficiency = amount |
| Construction | salts | salts | 233 | C1 | salt = item; 'r' .. at = spread of amount+picture; unlock = spread of amount+picture |
| Cooking | meals | meals | 30 | — | name = item; effect = text+perLevel; flavour = text |
| Cooking | recipes | recipes | 91 | G, L | prefix .. 'Fire' = spread of list of chance+amount; prefix .. 'Luck' = spread of list of chance+amount; prefix .. 'Spices' = spread of list of chance+amount |
| Cooking | ribbons | ribbons | 125 | C4 | rank = exact+picture; base = amount; step = amount; ones = exact; emperor = amount; equinox = amount; both = amount; all = amount |
| Cooking | kitchens | kitchens | 156 | N, P, T | order = exact; cost = coins+exact; speed = UNCOVERED:template ?; fire = UNCOVERED:template ?; luck = UNCOVERED:template ? |
| CoralReef | fish | fish | 54 | — | image = picture; coral = picture; place = area; pow = amount |
| CoralReef | kid | kid | 99 | C3 | number = exact; effect = text+perLevel+exact; unlock = amount; cost = amount |
| CoralReef | dancing | dancing | 121 | L | coral = item; cost = amount; bonus = UNCOVERED:lua logic |
| CoralReef | levelList | levels | 137 | — | level = field; upgrade = field |
| CoralReef | corals | corals | 169 | — | coral = picture; bonus = text; max = UNCOVERED:lua logic; cost = UNCOVERED:lua logic; growth = UNCOVERED:lua logic; costs = costs |
| Divinity | offerings | offerings | 40 | — | pleased = exact; 'c' .. at = spread of amount |
| Divinity | styles | styles | 51 | — | style = picture; level = amount; text = text |
| Divinity | links | links | 77 | C3 | name = picture; major = text; minor = text+perLevel+amount |
| Divinity | blessings | blessings | 111 | — | name = picture; blessing = text+perLevel; cost = costs |
| Dungeon | rooms | rooms | 100 | P | image = picture; room = UNCOVERED:lua logic; pass = amount; wazam = amount |
| Dungeon | jobs | jobs | 115 | P | icon = picture; text = UNCOVERED:lua logic; required = amount; note = UNREAD |
| Dungeon | frogParts | frogParts | 138 | — | image = picture; name = link; description = field; source = link; summons = link; chance = chance |
| Dungeon | grandfroggers | grandfroggers | 157 | L | image = picture; boss = link; parts = UNCOVERED:lua logic |
| Dungeon | summonItems | summonItems | 172 | C1 | item = item+amount |
| Dungeon | keychains | keychains' .. string.format('% | 191 | — | bonus = field; low = amount; medium = amount; high = amount |
| Dungeons | ranks | ranks | 47 | — | tens = exact; 'u' .. units = spread of item |
| Dungeons | party | party | 66 | P | size = exact; rate = UNCOVERED:lua logic |
| Dungeons | traits | traits | 84 | L | set = field; rank = exact; description = list of exact+picture |
| Dungeons | shop | group | 122 | P, T | item = UNCOVERED:template ?; description = field; cost = exact; unlock = spread of UNCOVERED:lua logic |
| Dungeons | enhancers | enhancers | 137 | P | icon = exact+picture; type = field; bonus = amount+name |
| Dungeons | passives | passives' .. wanted | 162 | — | stat = field; bonus = perLevel; most = amount |
| Enemy | masterClasses | classes | 342 | G, X | icon = picture; item = link; amount = amount; chance = chance |
| Enemy | dropTable | drops | 501 | X | (built from arguments) |
| Enemy | sources | sources | 585 | G, X | source = link; rolls = UNCOVERED:lua logic; chance = chance+exact |
| Equinox | upgrades | upgrades | 41 | — | upgrade = picture; description = text+perLevel; unlocks = field |
| Equinox | dreams | dreams | 55 | — | number = exact; dream = text; reward = text |
| Equinox | nightmares | nightmares | 67 | — | nightmare = text; reward = text |
| Equinox | bar | bar | 77 | — | upgrade = exact; fill = amount |
| Events | box_lines |  | 150 | — | opened = chance; chance = chance |
| Events | prizes |  | 178 | C1, L | prize = list of item+amount+exact; chance = chance |
| Events | shop |  | 202 | G | name = picture; price = exact; description = text |
| Events | spawn_tables |  | 230 | T | monster = UNCOVERED:template Enemy; chance = chance |
| Events | spawn_tables |  | 248 | — | count = exact; chance = chance |
| Events | box |  | 298 | — | item = item; chance = chance; amount = amount |
| Events | uses |  | 336 | — | item = item; chance = chance; amount = amount+exact |
| EventShop | shop | shop | 81 | T | upgrade = picture; price = amount+tooltip; description = text; source = link |
| Farming | seeds | seeds | 44 | C4 | name = picture+name; evolve = chance; crops = amount; note = amount |
| Farming | landRanks | landRanks | 85 | — | image = picture; rank = amount; name = field; value = amount; bonus = text+perLevel |
| Farming | stickers | stickers | 109 | P | image = picture; name = field; seed = name+link; bonus = text+perLevel |
| Farming | crops | crops | 148 | C4, P | name = exact+picture; evolve = chance; time = UNCOVERED:lua logic; exp = amount |
| Farming | market | market | 210 | G, L, R | card = list of costs+exact+text+name |
| Farming | marketCalc | marketCalc | 236 | G, R, X | card = UNCOVERED:template expansion |
| Farming | exotic | exotic | 266 | P | image = exact+picture; name = name; effect = text+perLevel; next = UNCOVERED:lua logic |
| Forging | cards | cardTabs | 66 | G, P | tab = field; slots = UNCOVERED:lua logic; card = item; roll = exact |
| Forging | cards | cardMultipliers | 75 | G | level = exact; multiplier = amount |
| Forging | cards | cardChances | 105 | G | 'r' .. r .. 'c' .. c = spread of UNREAD |
| Gallery | grades | grades | 34 | P | type = UNCOVERED:lua logic; tier = exact; effect = UNCOVERED:lua logic |
| Gallery | nametags | nametags | 45 | P | deposited = exact; multi = UNCOVERED:lua logic |
| Gaming | mutations | mutations | 116 | C4, P | name = exact+picture; effect = UNCOVERED:lua logic |
| Gaming | shellRanks | shellRanks | 183 | C4, R | rank = exact+picture; need = field |
| Gaming | fertilizer | fertilizer | 216 | — | picture = exact+picture; name = field; effect = field; cost = costs; note = field |
| Gaming | bogLog | bogLog | 229 | — | guess = exact; time = amount; chance = chance |
| Gaming | snails | snails | 238 | P | title = UNCOVERED:lua logic |
| Gaming | paletteTips | paletteTips | 247 | P | tip = UNCOVERED:lua logic |
| Grimoire | upgrades | upgrades | 37 | C1, P | image = picture; name = UNCOVERED:lua logic; bonus = text+perLevel; bone = costs+item; requires = amount; max = amount; note = field |
| Guilds | summary | summary | 74 | P | icon = picture; name = field; max = amount; effect = text+perLevel; needs = UNCOVERED:lua logic |
| Guilds | tasks | tasks | 97 | — | task = field; objective = amount; gp = amount; notes = field; rotates = field |
| Guilds | giftbox | giftbox | 116 | — | type = field; item = item; quantity = amount; chance = chance; note = field |
| Islands | costs | costs | 33 | — | island = picture; 'c' .. at = spread of amount |
| Islands | shimmer | shimmer | 45 | — | challenge = field; threshold = amount; most = amount |
| ItemTable | draw | items | 168 | X | column.key = spread of field |
| ItemUsedIn | render | usedIn | 321 | X | name = UNCOVERED:template expansion; quantity = UNCOVERED:template expansion; type = UNCOVERED:template expansion |
| JellyOperator | upgrades | upgrades | 84 | — | order = amount; image = picture; name = field; max = amount; effect = text+perLevel; research = amount; first = costs; growth = amount; total = amount |
| JellyOperator | tiers | tiers | 144 | C3, L | level = amount; effect = spread of text; fever = spread of UNCOVERED:lua logic; cost = spread of amount; total = spread of amount |
| JellyOperator | obstructions | obstructions | 165 | — | number = amount; image = picture; name = field; hp = amount; seconds = amount; kill = amount; bonus = text |
| JellyOperator | cells | cells | 189 | — | image = picture; name = field; upgrade = field; slots = amount; damage = amount; attack = amount; dps = amount; passive = text; special = text |
| JellyOperator | cellLevels | cellLevels | 215 | — | level = amount; next = amount; total = amount; damage = amount |
| Killroy | rooms | Rooms | 243 | C3, N, P | upgrade = picture; runs = amount+exact; effect = perLevel+chance+item+amount+exact; formula = UNCOVERED:lua logic |
| Killroy | prime |  | 283 | G, R, T | kills = amount+exact; multiplier = tooltip |
| Laboratory | nodes | nodes | 38 | P | image = picture; name = UNCOVERED:lua logic; effect = text |
| Laboratory | jewels | jewels | 103 | C1, L, P, T | picture = item; name = UNCOVERED:lua logic; effect = text+perLevel; cost = UNCOVERED:template ?; next = parserfn |
| Laboratory | chips | chips | 118 | C1, L, P, T | picture = item; name = UNCOVERED:lua logic; effect = text+perLevel; cost = UNCOVERED:template ?; next = parserfn |
| LegendTalents | talents | talents | 85 | C3 | image = picture; name = field; description = text+link; max = amount+link |
| LimitedSpecials | period_text | period ' .. period.first | 135 | P, T | image = picture; name = tooltip; description = UNCOVERED:lua logic; max = exact; costs = costs+exact |
| Mechanics | drops | drops | 29 | — | rate = exact; half = amount; whole = amount |
| Mechanics | giants | giants | 43 | — | count = exact; chance = chance |
| Mechanics | library | library | 56 | T | talent = UNCOVERED:template TalentIcon; membership = amount |
| Mechanics | slots | slots | 73 | P | what = UNREAD; id = spread of UNREAD |
| Minehead | upgrades | upgrades | 57 | C2, C3 | image = picture; name = field; max = amount; effect = costs+exact+text; research = amount |
| Minehead | opponents | opponents | 100 | C3 | picture = picture; bonus = exact+text; intro = field; hp = amount; charges = amount |
| Minigames | draw | name | 38 | C2, C3 | name = exact; effect = costs+text |
| Minigames | rings | rings | 88 | — | name = exact; points = amount; stops = exact |
| Minigames | wind | wind | 114 | — | hits = amount; speed = amount; direction = amount |
| MultiMeritocracy | bonuses | bonuses | 23 | — | image = picture; buff = text+perLevel |
| Obols | slots | slots | 42 | — | 'slot' .. n = spread of exact |
| Obols | combining | combining | 69 | — | what = field; 'tier' .. at = spread of field |
| Obols | reroll | reroll | 97 | — | stat = field; shape = spread of exact |
| Obols | fragmenting |  | 109 | — | tier = field; base = amount; achievement = amount |
| Orion | upgrades | upgrades | 41 | C2, C3 | image = picture; name = field; unlock = amount; effect = costs+text |
| Orion | bonuses | bonuses | 56 | C3 | image = picture; bonus = amount+text |
| Orion | megas | megas | 74 | — | image = picture; name = field; effect = text |
| Poppy | draw | name | 38 | C2, C3 | image = picture; name = field; effect = costs+text |
| Poppy | bonuses | bonuses | 60 | C3 | image = picture; bonus = amount+text |
| Poppy | megas | megas | 78 | C2, C3 | image = picture; name = field; effect = costs+text |
| PostOffice | streaks | streaks | 53 | — | id = spread of amount |
| PostOffice | boxes | boxes | 94 | C3 | image = picture; name = link; bonus1 = UNREAD; bonus2 = UNREAD; bonus3 = UNREAD; most = amount |
| PostOffice | orders | orders | 118 | — | item = item; base = amount |
| PostOffice | rewards | rewards | 134 | — | item = item; quantity = amount; chance = chance; least = amount |
| QuestItems | draw | name | 67 | X | name = UNREAD; image = UNREAD; used = UNREAD; price = UNREAD; source = UNREAD |
| RandomEvents | events | events | 32 | C1, L | picture = picture; rewards = list of chance+item; task = field |
| Research | observations | observations | 35 | — | name = picture; level = amount; roll = amount; hint = text; found = area |
| Research | postyNotes | postyNotes | 49 | — | image = picture; description = text; level = amount |
| Research | shapes | shapes | 64 | — | image = picture; name = field; effect = text |
| Research | lenses | lenses | 135 | — | lens = picture; effect = text |
| RoyalArmory | units | units | 105 | — | level = amount+exact; unit = field; world = exact |
| RoyalArmory | commandRanks | commandRanks | 124 | P | rank = amount+exact; unit = UNCOVERED:lua logic |
| RoyalArmory | table | upgrades | 183 | C3 | shelf = exact+picture; image = exact+picture; name = exact; bonus = text+perLevel+amount+exact; resource = exact+picture; requires = amount+exact; max = amount+exact; first = amount+exact; scaling = amount+exact; toMax = costs+exact |
| RoyalGuardian | statues | statues | 46 | C1, C3 | name = exact; bonus = text+perLevel; restore = item+amount; restoreChance = chance; enchant = item+amount; enchantChance = chance+exact |
| RoyalGuardian | orblets | orblets | 83 | — | name = name; bonus = text+perLevel; max = amount; cost = costs |
| RoyalGuardian | flairs | flairs | 106 | — | statue = item; marble = item; 'tier' .. tier = spread of exact |
| RoyalGuardian | outposts | outposts | 116 | — | world = field; map = area; kills = amount |
| SailingShips | table | kind | 62 | G | 'ship' .. slot = spread of amount; value = spread of amount |
| SailingShips | islands | islands | 154 | L | index = exact; name = field; normal = item; rare = item; distance = amount; cloud = amount; exp = amount; relics = UNCOVERED:lua logic |
| SailingShips | artifacts | artifacts | 190 | G | name = item; main = field; 'form' .. at = spread of exact |
| SailingShips | captains | captains | 227 | G | 'most' .. tier = spread of amount |
| SailingShips | slots | slots | 242 | P | id = spread of UNREAD |
| SailingShips | frames | frames | 254 | P | id = spread of UNREAD |
| SailingShips | chests | chests | 266 | — | chest = exact+picture; name = exact+picture; chance = chance |
| SaltLick | upgrades | upgrades | 35 | C3 | text = text+perLevel; material = item; cost = costs; bonus = perLevel+amount; max = amount |
| SetBonuses | sets | sets | 42 | L | name = field; bonus = text+perLevel; requirements = list of item |
| SetTable | render | set | 82 | G, X | group.slot = spread of UNCOVERED:lua logic |
| Skilling | nodes | name | 61 | L | name = link; image = picture; product = item; first = amount; every = amount; two = amount; three = amount; four = amount; exp = amount; area = UNCOVERED:lua logic |
| Skilling | fish | fish | 83 | — | fish = item; pool = field; depth = exact; efficiency = amount; exp = amount; attack = amount |
| Skilling | anvilPoints | anvilPoints | 96 | C1 | points = item+amount+exact; drop = item; quantity = amount |
| Skilling | forgeTimes | forgeTimes | 110 | C1, T | ore = item+amount; time = amount+exact+parserfn; bar = item |
| Skilling | oils | oils | 126 | — | oil = item; boost = amount; consumed = amount |
| SkillMastery | level_table | list | 177 | P | level = amount; bonus = UNCOVERED:lua logic |
| SkillMastery | sneak_table | Sneak | 225 | — | rank = exact; skill = field; account = field |
| SkillMastery | overview | all | 276 | G, L, R | skill = picture; bonus = amount+exact |
| Sneaking | floors | floors | 138 | G, L, T | floor = exact; boss = exact+picture; loot = list of item+exact+tooltip; stealth = amount; door = amount; coins = amount; exp = amount |
| Sneaking | untie | untie | 152 | — | character = exact; floor = exact |
| Sneaking | upgrades | upgrades | 173 | — | upgrade = picture; bonus = text+perLevel; cost = costs |
| Sneaking | emporium | emporium | 190 | — | bonus = picture; description = text; price = amount; note = field |
| Sneaking | scientist | scientist | 204 | — | image = picture; name = field; bonus = text |
| Sneaking | helmets | helmets | 215 | — | name = item; drop = field; source = field |
| Sneaking | weapons | weapons | 242 | G | item = item; base = amount; drop = field; source = field |
| Sneaking | charms | charms | 271 | — | item = item; description = text+perLevel; drop = field; source = field |
| Sneaking | gems | gems | 317 | G | item = item; description = text+perLevel; drop = field; source = field |
| Sneaking | pristine | pristine | 336 | G, R | charm = item; bonus = text |
| Sneaking | symbols | symbols | 347 | P | item = item; bonus = UNCOVERED:lua logic |
| Spelunking | elixirs | elixirs | 184 | — | image = exact+picture; effect = exact |
| Spelunking | shop | shop | 351 | G, T, X | image = exact+picture; name = text; effect = UNCOVERED:template Autolink; cost = UNCOVERED:cargo query; max = amount+exact; unlock = exact |
| Spelunking | chapters | chapters | 447 | G | bonus = perLevel+exact; pages = amount+exact; 'stack' .. at = spread of chance |
| Spelunking | pageReads |  | 466 | — | levels = exact; can = amount+exact; always = amount+exact |
| Spelunking | auto | auto | 509 | P | tier = amount; needs = amount+link; between = amount; perSecond = amount; relative = amount; elixir = amount; hole = amount |
| Spelunking | autoElixirs | autoElixirs | 560 | C1, P | elixir = picture; rule = chance+amount+exact+picture |
| Stamps | list | kind | 63 | — | name = item; bonus = text+perLevel; source = field |
| StarSigns | constellations | constellations | 129 | G, T | name = picture+link+parserfn; area = area; requirement = field; points = amount; notes = field |
| Summoning | battles | name | 99 | X | name = UNREAD; enemy = UNREAD; bonus = UNREAD; attack = UNREAD; hp = UNREAD; speed = UNREAD |
| Summoning | upgrades | mw.ustring.lower(shown.name) | 135 | — | image = picture; name = field; description = text+perLevel; cost = costs; max = amount |
| SushiStation | sushi | sushi | 135 | C3 | tier = exact; image = exact+picture; name = exact; bonus = exact+text; knowledge = text+perLevel+exact |
| SushiStation | upgrades | upgrades | 175 | C3 | image = exact+picture; research = amount+exact; name = exact; bonus = text+perLevel+exact; perLevel = amount+exact; max = amount+exact; first = costs+exact; mult = amount+exact; toMax = amount+exact |
| Tasks | task | task.name | 158 | C1 | tier = exact; text = amount; rewards = amount+picture; note = exact |
| Tasks | dailies | dailies | 179 | C1 | name = field; text = amount; rewards = amount+picture; note = exact |
| Tasks | shop | Merit Shop | 227 | C1 | image = picture; text = link; cost = amount+picture; tiers = amount; note = exact |
| Tasks | unlocks | unlocks | 257 | C1 | number = exact; first = amount+picture+link; second = amount+picture+link |
| Tasks | trophies | trophies | 270 | — | unlock = field; trophies = amount; step = amount |
| Tasks | tabs | tabs | 280 | — | tab = field; unlocks = amount |
| Tesseract | upgrades | upgrades | 67 | C1, C3 | image = picture; name = field; bonus = text+perLevel+amount; tachyon = costs+picture; requires = amount; max = amount |
| TheRift | challenges | challenges | 52 | P | level = exact; picture = picture; name = link; health = amount; task = exact+name |
| TheRift | bonuses | bonuses | 75 | P | level = exact; icon = exact+link; bonus = link; description = text |
| Tome | bonuses | bonuses | 123 | C4, G | bonus = picture+text+name; effect = text+perLevel; source = field |
| UpgradeVault | upgrades | upgrades | 96 | C3 | upgrade = picture; bonus = text+perLevel+amount; cost = costs+coins; requires = amount; note = field |
| UpgradeVault | glimbo | glimbo | 113 | — | material = item; vault = item; bogo = field |
| WeeklyBattles | tasks | tasks | 33 | C3 | task = text; description = amount+text |
| WeeklyBattles | actions | mw.ustring.lower(wanted or '') | 56 | — | action = text |
| WeeklyBattles | trophies | trophies | 76 | — | 'd' .. at = spread of amount |
| WeeklyBattles | items | items | 159 | C1, T | item = item; price = item+amount+text; text = text |
| WindWalker | abominations | abominations | 46 | — | area = area; name = field; hp = amount; weakness = picture; bonus = text; dust = picture |
| WindWalker | compass | compass' .. wanted | 127 | C1 | name = picture; text = text+perLevel; cost = costs+picture; max = amount |
| Worship | prayers | prayers | 52 | C4, P | wave = item; prayer = picture+link; bonus = text; bonusRange = UNCOVERED:lua logic; curse = text; curseRange = UNCOVERED:lua logic |
| Worship | totems | totems | 72 | P | name = UNCOVERED:lua logic; image = picture; level = exact; charge = exact; soul = item; area = area |
| Worship | towers | towers | 94 | L | name = field; image = picture; text = text; materials = UNCOVERED:lua logic; traits = list of text |
| Worship | ranks | ranks | 112 | — | name = exact; skull = exact+picture; health = amount |
| Worship | sizes | sizes | 122 | N | name = field; speed = UNREAD; health = amount; notes = UNREAD |
| ZenithMarket | purchases | purchases | 33 | — | name = name; bonus = text+perLevel; max = amount; cost = amount; total = costs |
