# Bonus text to the per-level standard, and the last game tables

Read for task W24. Numbers are global across this directory; this file starts at
650 to stay clear of the numbers W25 and W26 take while running beside it (615 the
highest on 2026-10-03). The survey these rest on was measured on 2026-10-03 on the
live wiki: `bonus_sweep.py` over 2,834 articles, 335 `X`/`x` on 30 pages and raw
game markers on 9 pages.

The standard itself is decisions 296, 483, 497 and 564: a game fill-in marker is
drawn `{N per level}` where the value per level is known, a written formula where
it is not linear, `X` only where the game fills the value from a save, and a
diminishing bonus's range.

---

## Rulings of 2026-10-03 (the question round)

All recommendations taken: *"Go with your recommendations for all."*

**650. A hand-written line naming one game source is filled with that source's
formula, as a one-off edit.**
- Drop Rate's "Droppin Loads +x% Drop Rate" (bubble `decay`, 40, 70) reads
  `+{40 × level ÷ (70 + level)}% Drop Rate`; Minigames' "DMG +1% +x% Damage to
  Monsters" reads `+{1 per level}% Damage to Monsters`.
- Applies to the lists of sources on Drop Rate, Coins, Construction, 3D Printer,
  Breeding, Divinity, Giant Monsters, Alchemy, Worship and Research, and to the
  Minigames tables. A line whose value the game reads from a save (Arcane
  Cultist's crystal, by kills) keeps `X`.
- **Reason:** the value is the game's in every case; `x` hides a number the bot
  holds.
- **Rejected:** leaving `X` where the prose explains a mechanic.

**651. The Guilds article's bonus table is drawn by `Module:Guilds`.**
- A summary function draws the 17 bonuses (name, max level, effect with its
  formula, requirement) from `Module:Guilds/data.json`, which already holds x1,
  x2 and form for each; the hand-written `Guildbonuses/row` table is replaced by
  the call in one edit. Bonus GP for small guilds keeps the wiki's text, as the
  Guild Bonuses page's boxes do.
- **Reason:** the article otherwise carries a hand copy of data the bot
  publishes, and the copy's `+x` is the defect.

**652. Kill caps stay hand-written.** The game's `HourlyKillRate` reads the
player's stats and the monsters on screen; the wiki's figures are a third
party's calculation under stated assumptions. Named in the report, not drawn.

**653. A sushi's knowledge bonus is drawn per knowledge level with the tier
factor folded in.**
- The game: `KnowledgeBonusSpecific` = base × knowledge level ×
  min(2, 1 + perfected) × (1 + (tier − 1) ÷ 30).
- Fish Eggs (tier 1, base 20): `+{20 per level}% more Bucks generated`; Eggroll
  (tier 2, base 2): `+{2.067 per level}% bonus Knowledge XP`; Live Squid
  (tier 20, base 10, a `}` multiplier): `{1 + 0.1633 per level}x higher Fuel
  Capacity`.
- One line under the table: the bonus doubles once the sushi is perfected. The
  "Base Value / Level" column keeps the game's base.
- **Rejected:** the formula written out per row (`{2 × (1 + 1 ÷ 30) per level}`).

**654. A sushi upgrade's marks follow the game's screen.** `{` is the bonus per
level; `}` is `(1 + {N/100 per level})`; `$` is `{1 + 0.01 per level}` on rows
2–5 and 9–12, and stays `X` where the screen reads the fuel cap, the fuel rate,
the highest cook tier or a slot's effect (rows 1, 8, 6, 14).

**655. A bubble's Quick Look bonus is its formula.**
- DROPPIN LOADS `+{40 × level ÷ (70 + level)}% Drop Rate`; CALL ME BOB
  `+{25 + 2.5 per level}%`; CALL ME POPE `{1 + 2.4 × level ÷ (70 + level)}x`;
  ROID RAGIN `+{1 per level} Total STR` (`addDECAY`: linear to level 50,000).
- The three TOOLS bubbles' `$` is the tool list the game writes in code
  (*"…Hatchets and Worship Skulls."*), filled from a code fact. The damage and
  liquid-cap bubbles' `$` reads Max HP, movement speed, Max MP or combined
  Alchemy LV and stays `X`. CROPIUS MAPPER's "Total bonus: $" is dropped (657).

**656. A diminishing bonus with its values on the page shows their range.** The
Beanstalk's "Increases Mining Efficiency by X%." reads "by 17.2% → 34.2%" (a
stack of 10K to 1M), the values `Module:Beanstalk`'s stack table already holds.

**657. A line or sentence that only reports the player's total is dropped.**
- "Total Bonus: +X% Tempest Drop Rate", "Current Research AFK rate: X%",
  "Total bonus: Xx" (Kaipu): the wiki has no save to fill them from, as
  `Module:GameTable`'s `withoutTotals` and the Royal Armory already rule.
- **`X` stays where the save value sits inside the bonus sentence**: "Increases
  base damage by +X. This bonus increases based on how much Max HP you have
  above 250."

**658. A card's effect is filled per tier.** "Mimic Card +{% Total Drop Rate"
reads `+{2 per tier}% Total Drop Rate`, the card's bonus per tier
(`Module:ItemRows`' `cards`; Drop Rate is its only page).
- **Rejected:** dropping the mark (`+% Total Drop Rate`).

**659. `{` after a number in an item's description is a plus.** Dungeon Loot
Dice's "Dungeon Rank 10{" reads "Dungeon Rank 10+", the game's font drawing `{`
as a plus glyph, as `Module:Equinox` already writes. Limited to item
descriptions where `{` follows a digit.

**660. `bonus_sweep.py` becomes a check.**
- It removes conforming fills from the full text (braces holding a number or a
  level word) before matching, then fails on a raw `{`, `}` or `$` and on any
  `X` not in a reviewed list of save readouts, each entry with its page, text
  and reason.
- The editors' heading "Advice 4 $" on Secrets is not a game marker (the game
  has no such title) and is allowed.
- A blank where a number belongs ("+% Big Nugget Luck" on Gaming, "+% Cash" on
  Guilds) is listed by the check for review and does not fail it: the brief
  measures game markers and `X`, and a blank in an editor's sentence is not
  always a number the bot holds.

**661. The Worlds area features are drawn from data for the rows the game
holds.**
- Each area's enemies (`MapRepo`), NPCs (`MapLayoutRepo`, `NpcRepo`), skilling
  nodes, vendors (`VendorRepo`) and worship totems (`WorshipRepo`) come from the
  repositories: about 280 of 351 rows.
- The wiki's descriptions ("Convert Ore to Bars"), kind labels, area ID codes
  and the station rows (whose only game name is a sprite such as `Furnace`) are
  carried word for word into `Data:Worlds Notes`.
- **Rejected:** leaving the page hand-written.

**662. `Module:Caverns` writes the standard notation.** Its own `+(1 per lvl)`
and `(1 + 0.05 per lvl)x` (68 rows on Sentinel Passages and Bolaia) become
`{1 per level}` and `{1 + 0.05 per level}x`, per decision 483.

## Rulings that follow from the survey (no question needed)

**663. A mark the game fills from the upgrade's own level and other systems is
drawn with the upgrade's own share.** Grind Time coral's `{` is
`10 × coral level` plus Clamworks, Minehead and Meritocracy shares read from a
save; it reads `+{10 per level} LVs`, as every table leaves out global
multipliers.

**664. The tables already drawn are named as done.** Guild Giftboxes
(`{{#invoke:Guilds|giftbox}}`), the Gaming Superbits pages and Construction's
Jewel and Boost cogs are drawn from data on the live wiki; the catalogue of
2026-10-03 lists them from an older inventory.

**665. Unread tables that are the wiki's own are named, not drawn.** Underground
Overgrowth's Jar Production and Gilded Jars tables are prose explanations;
Glowshroom Tunnels' Thanks lists contributors; Zen Cogs' stats are descriptions.
The Justice monument's two dialogue lines are code literals and are drawn from a
code fact. Basic Cogs get one attempt at a `basic_cog_roll` fact (which tier
reaches which body); if the rating thresholds cannot be read, the table is named
with that reason.

## Rulings of 2026-10-03 (the shared per-level helper, with W25)

**666. One helper writes every per-level fill, owned by W24.**
- Data carries the curve, never its text: Python `shared.curve()` publishes
  `{"kind", "per" | "x1", "x2", "base", "multi", "counter"}` (absent keys left
  out). Kinds: `add`, `decay`, `decayMulti`, `addDecay`, `double`, `ceil`.
  `per_level()` stays for its callers and is written through it.
- Lua: the new `Module:PerLevel`, `text(curve)`, writes the notation. W25 adds
  the `data-` span and the Calculator gadget inside it; `Module:GameTable`'s
  `perLevel` calls it after W26 merges, so W25's hold on GameTable stands.
- **Reason:** W25's level boxes need each fill's curve as data, and one
  function is the one place a later change is made.
- **Rejected:** the helper inside `Module:GameTable` after W26 merges (W24's
  fills would be hand-built meanwhile).

**667. A multiplier is written `{1 + 0.01 per level}x`.** The game's `}` mark
reads one shape everywhere: W24's fills from the start, and each existing
module (`(1 + {0.01 per level})` on Jelly and Tesseract, `{1 + 0.12 per level} x`
on Research, `'''{1 + 0.01 per level}'''` on Farming) when it moves onto the
helper, rendered before and after with the maintainer's go per module.
- **The fill writes no `x`** (the maintainer, on W25's finding): the game's
  text carries it after the mark (`}x higher Fuel Capacity`, `{x Worship
  Charge`), so `{1 + 0.01 per level}` plus the game's `x` reads as above; a
  fill that wrote its own read `xx`. A multiplier drawn with no game text
  around it adds its own `x` at the call.

## Rulings of 2026-10-03 (brief part 2: rows in calls and notes)

All recommendations taken: *"Recommended for all."*

**668. An article's call ends as options only.** `Caverns|collectibles`,
`lampWishes`, `monumentRewards` and `braveryLines` keep their caption and
header tooltips; a collectible's page, a wish's bonus and costs, a reward's
wave and every foe's name come from data (code facts where the game computes
them); pictures come from the subject's file mapping, misspelt file names
kept (`Minecraft_Gem`, `Tabule_Rasastone`); the wiki's words (Kaipu's divider,
the wishes' notes) are `TableNote`s on `Data:Caverns Notes`. The four Chart
pages are drawn by a `chart` function in `Module:Alchemy` that calls the
editors' `Module:BubbleGraph` once per bubble from the data; BubbleGraph is
not changed.

**669. How a bonus stacks is the wiki's remark and stays a note.** Bonus
Ballot `type`, the monuments' `Buff Type` and the lamp wishes' `Notes`
("Multiplicative", "Additive to star sign") are analysis the game does not
label.

**670. A note that overrides the game's text is removed once the table draws
the game's text.** Legend Talents, Minehead, Laboratory, Grimoire, Orion,
Poppy, Coral Reef, Salt Lick, Sneaking, Multi Meritocracy and Event Shop
notes that restate the game's text are shown row by row before removal; a
note keeps only what it adds (links, a remark).

**671. Order: part 1's fills, then part 2's calls, then the notes fields**, all
in W24; each "confirm" field gets a code read before it moves to data.

**672. A go is asked for after a sandbox pass and a change list.** Each draft
is saved under the bot account's `User:<account>/sandbox/W24/<page>` and its
render scanned; a draft module's output goes there as static wikitext. One
page, `User:<account>/sandbox/W24/Changes`, lists every changed line with the
removed text in red and its replacement in green, unchanged context in grey.
The maintainer reviews on the wiki: a chat widget is not shown to them.

**673. Hand-written formulas name their counter.** A value that grows with
something other than the level writes that counter: `{1 + 0.05 per God Rank}x`,
Golden Bread's `{1.5 × log(1 + stack) × (1 + log(1 + stack) ÷ 2.14)}%`, stack
being the foods in the slot. A prayer's round(base × max(1, 1 + (level − 1)/10))
is written `{18 + 2 per level}` for base 20. A bonus compounding per God Rank
says so: Coral Kid's `{1 + 0.2 × level ÷ (25 + level)}x Class EXP per God
Rank, multiplied together`.

**674. Bonus GP for small guilds is drawn from the game** (amends 651). The
guild screen writes `}` as 100 less the bonus's decay and `]` as the level
plus 10: `+{100 − 200 × level ÷ (50 + level)}% GP earned if your guild has
{10 + 1 per level} members or less`. Module:PerLevel writes a decay with a
negative `x1` and a base as `base − |x1| × level ÷ (x2 + level)`.

**675. A text the screen cuts with `...` is joined to its second line.** The
screen shows the two lines in turn; the table writes them as one, joined with
one `...` ("added to your... Storage Chest every week."). A second line that
runs into a readout (Guild Gifts' timer) ends at its last full sentence.

**676. The Guilds summary table keeps the game's order**; it stays sortable.

**677. Cooking's meal levels run to the game's cap and draw as a board.**
`CookingMealLevelCostRepo` runs to `CookingR("CookingMealMaxLVlol")` with
everything that raises it at its most (160); `Module:Cooking` `p.levels` draws a
plate per level, ten to a row (Module:GameTable's board). Plate names are the
wiki's, on Data:Cooking Notes (table `plates`, row = the picture's number);
plates the article never named are named for the game material whose design
they match (Magma, Glacier, Emerald, Cobalt), numbered within the tier.

**678. Legend Talents show the Research Grid's extra max level.** A raised
talent's MaxLV carries `(+3)`, hover and link to its square's anchor on the
Research page (`research-grid-<n>`, the square's place among the drawn squares,
computed by the bot as Module:Research numbers them), and a line under its text
linking the same square. The square raises Max LV by its level (`|`), to its
own most levels.

**679. A game sentence gets its links from Module:Autolink, not a note.** A
note that rewrites a description to add links replaces the whole cell and goes
stale; the module links Data:Autolink's terms in the game's text instead, and
such notes are removed (decision 670). Legend Talents' 9 were removed with 11
terms added.

**680. The Justice monument's endings and the basic cogs are drawn from the
game** (decision 665's attempt succeeded). `justice_endings` reads the judge's
two end-of-run lines; `basic_cog_roll` reads each cog tier's starting level,
its highest body suffix and each body's name. The pictures keep the wiki's file
names; the Ending labels and "(Broken)" stay the article's.

**681. A Worlds row follows a rule; notes hold only what differs.** An enemy is
`[[File:<Name> Idle.gif]] [[<Name>]] Enemy`, an NPC `[[File:<Name>.gif]]
[[<Name>]] NPC`, a skilling node `[[File:<Node>.png]] [[<Skill>|<Node>
(<Skill>)]] Source for {{ItemDisplay|<drop>}}`, from the game's names. A row the
wiki writes otherwise (Doggy's link to Pets, "NPC / Statues Interface") carries
its own picture, link or description on Data:Worlds Notes.

**682. A Worlds area lists what the game places there**, including NPCs the
article did not list (Clown and Bort in Blunder Hills town); a row with no
picture on the wiki shows its name without one until an editor adds it.

**683. A station is drawn where the map places its sprite, named by the
notes.** The game names a station only by its sprite (`Furnace`, `Anvil`,
`Chest`, `GrassShopKeep`); the row exists when the map's layout places that
sprite and Data:Worlds Notes names it (Forge, Anvil, Storage Chest). A sprite
the notes do not name (decoration such as `ShopSmoke`) draws no row.

**684. The Worlds rows the NPC data does not hold are read from the scenes' own
code.** `scene_monsters` reads the monsters each map's behaviour spawns and those
a quest item's drop calls up on a map (the minibosses, The Hole's enemies);
`scene_pictures` the pictures a map's code gives the actors it places or makes
(Doggy, the Island Expedition Board and Raft, the Toucans). Both place a call by
which scene's prototype holds it (`extract.scene_code._scene_bodies`). A map's
exit into another world is a portal row, drawn where a note names it. Four rows
stay hand-written: Spirit Village's Farming and Dojo Tower and Shimmerfin Grove's
Spelunking (their sprite cannot be told from the code without reading the click
handlers), and Rift Ripper under The Rift (the game places him in The Untraveled
Octopath, which lists him from the data).

**685. A module a page calls many times reads its notes once per page.** A
`Module:<Subject>/Notes` returns the parsed notes and the module loads it with
`mw.loadData`; such a module is tested on a sandbox page that calls it as many
times as the article does, its `scribunto-limitreport-timeusage` read before
the article goes out.

**686. The Caverns calls are drawn by these rules** (decision 668 applied):
- A wish's Buff is its game text with each mark filled per wish
  (`{25 per wish}`); where the bonuses are lines after the Lamp's opening line,
  the opening is left out. A wish whose text states no bonus keeps its text; a
  `buff=` note replaces it.
- A wish's cost per wish is the game's: flat, `intervalAdd` with counter
  `wish` where the cost rises by 1 every `1 / per` wishes, or the curve of
  `LampWishCost` for wishes 0 and 2. A wish costing 999 reads "Not yet in the
  game".
- A monument reward's first wave is the first wave at which the game's roll,
  with its random part at its largest, reaches the reward; waves are numbered
  from 1 (the counter plus 1, as each monument's screen writes it). The Opal
  replaces a first choice from wave 1.
- Each monument's Buff Type notes are a table of their own (`braveryRewards`,
  `justiceRewards`, `wisdomRewards`), so a monument's table reports only its
  own unmatched notes.
- A Bravery foe past `HolesInfo[33]` is named by the game's text,
  `;]_BORED_GAMER_<n>`, drawn in the foe font: `;` is a colon and `]` a
  slash (the game's pictures `;_w.png`, `]_w.png`), so ":/ BORED GAMER 1";
  the maintainer's reading, confirmed from the pictures.
- `Module:PerLevel` writes a counter's plural with `es` after s, sh, ch and x.

**687. The Alchemy Chart pages are drawn by `Module:Alchemy` itself.**
`Module:BubbleGraph` no longer exists on the wiki (the four Chart pages were
script errors), so decision 668's call to it is replaced: a `chart` function
draws each bubble of a cauldron from the data (picture, name, the game's
description with its per-level fill, and its value every 25 levels from the
game's curve). Maintainer's ruling of 2026-10-04.

**688. Decision 670's notes, row by row** (maintainer: "Take all
recommendations", 2026-10-04; review page `sandbox/W24/Notes 670`):
- Removed where the note is an older wording of the game's text, corrects only
  its spelling or capitals, or only adds a link Data:Autolink can make: Event
  Shop Tiny Cog Twins; Grimoire Femur, Ribcage and Cranium Hoarding; Laboratory
  Unadulterated Banking Fury and Sigils of Olden Alchemy; Multi Meritocracy's
  Stamps and Statues; Poppy's tasty Fishbait and fishy discount; Sneaking's
  Revenge of the Pickle description.
- Trimmed to what the note adds, drawn after the game's text: Coral Kid
  upgrade 1 (King Doot), No Bubble Left Behind, Fractal Megafeather and
  Eclectic Megafish (their footnotes).
- Kept until the table draws the game's value: Minehead's Numbahs, Grid
  Expansion and Miney Damagey Synergy (their marks are filled from the game,
  then the notes go); three Laboratory jewels and Salt Lick's Redox Salts wait
  for a code read.

**689. Decision 688's code reads.** Salt Lick's Redox Salts: the game gives
obol type k `ceil((level − k) / 4)` more slots, one slot a level in turn
(Circle, Square, Hexagon, Sparkle), 8 at the most level: the table's
"{1 per level}, +8 Max" is the game's and the note ("+4 Slots/Level, +8/type
Max") goes. The Deadly Wrath, North Winds and Eternal Energy jewels are
unlocked by the Tesseract upgrades "Jewel of …" ("Permanently unlocks a new
Jewel in the Lab"), not sold at the Jewel Spinner (their spinner cost is one
filler for all three): the data names the upgrade (`unlockedBy`), the table's
cost cell says so and the rotation date is a dash, and the three notes go.
