---
task: W24
bump: minor
format: true
renderer: false
---
- **One per-level notation** (decisions 666-667, 673): `shared.curve` in the
  bot and `Module:PerLevel` on the wiki write every fill from the curve the
  data publishes, never from text. Kinds: `add` (and `addDecay`), `decay`
  (with a base, and falling from it), `decayMulti`, `double`, `ceil`,
  `cheaper`, `power`, `intervalAdd` (`{x1 + 1 per x2 levels}`); an `offset` on
  every kind; a `counter` other than the level, written in its plural after
  "per N" (`per 2 wishes`). Forms `value`, `multi` (`{1 + 0.01 per level}`,
  the game's own x after it) and `up`. Each fill is a `gt-per` span the
  GameCalculator gadget reads.
- **Bonuses filled from the game** (part 1): Sushi Station's knowledge and
  upgrade marks; the cauldrons' bubbles (their scaling, the TOOLS bubbles'
  `$`); Coral Reef, Coral Kid and Dancing Coral; Wind Walker's compass; Jelly
  Operator; Mr Minehead's upgrades, including the descriptions the screen
  writes itself (Numbahs 2 → 19, Grid Expansion 4x3 → 12x6, Miney Damagey's
  sentence up to the player's own figure); Legend Talents; the Beanstalk's
  ranges by stack; Obols' reroll tops per tier; item cards per tier; an item
  description's `{` beside a digit as a plus; Farming's market; the Caverns'
  Fountain, Cove and Dawg Den amplifiers (the amplifiers as the game's
  `AmpDebuff` formulas); the guild bonus screen; the Kaleidoscope's lens.
- **Tables whose rows lived in calls or notes** (part 2, decisions 668-689),
  each drawn by its module from the data, the call keeping only its options:
  - Guilds' bonus table and summary; Cooking's meal levels to the game's cap
    (160) as a board, with the plate pictures; Legend Talents' Research Grid
    extra max level, linked to its square, and their descriptions through
    `Module:Autolink` (11 terms on `Data:Autolink`);
  - the Justice monument's endings; the basic cogs' bodies per tier;
  - Worlds: 140 calls of `Module:Worlds` over `Module:Worlds/data.json`, each
    area's enemy, NPCs, nodes, bosses, critters, minibosses, vendor, portals
    and the pictures its map and its scene code place; the wiki's own words on
    `Data:Worlds Notes`, read once per page through `Module:Worlds/Notes`
    (`mw.loadData`); 4 rows stay hand-written (decision 684);
  - The Caverns' `lampWishes` (the game's text per wish, its costs by wishes
    made), `monumentRewards` (each reward's first wave from the game's roll),
    `braveryLines` (every foe the game's, the 25th in the foe font: `;]` is
    `:/`) and `collectibles` (page and picture from the data);
  - the four Alchemy Chart pages, drawn by `Module:Alchemy` `chart` (each
    bubble's value at levels 25 to 250 and at 1,000 and 10,000):
    `Module:BubbleGraph`, which they called, no longer exists.
- **Notes that stood in for the game's text** (decisions 670, 688, 689): 16
  removed, 4 trimmed to the line they add (a note's `after`, drawn under the
  game's text, in `Module:CoralReef` and `Module:Laboratory`); the three
  Tesseract jewels name the upgrade that unlocks them (`unlockedBy`).
  Legend Talents' 9 description notes went with Autolink (decision 679).
- **Code facts** (new): `alchemy_bubble_fills`, `amp_debuffs`,
  `basic_cog_roll`, `bravery_overflow_name`, `compass_fills`,
  `fountain_fills`, `guild_bonus_screen`, `jar_collectible_pages`,
  `jelly_upgrade_fills`, `justice_endings`, `lamp_wish_costs`,
  `legend_talent_fills`, `minehead_upgrade_fills`, `monument_reward_waves`,
  `scene_monsters`, `scene_pictures`, `sushi_upgrade_fills`; table rules
  `research_lens_rules` and `CookingMealMaxLVlol`.
- **Repositories** (new, each over a code fact or a section): AlchemyBubbleFill,
  AmpDebuff, BasicCogTier, BasicCogBody, BraveryOverflowName,
  CompassUpgradeFill, FountainUpgradeFill, GuildBonusScreen,
  JarCollectiblePage, JellyUpgradeFill, JusticeEnding, LampWishCost,
  LegendTalentFill, MineheadUpgradeFill, MonumentRewardWave,
  ResearchLensFill, SceneMonster, ScenePicture, SushiKnowledgeBonus,
  SushiUpgradeFills; `repos.screen_fill` reads a screen's fill (its number and
  unit, a list picked by level, the pieces of a joined text).
- **The check stays**: `.claude/scratch/bonus_sweep.py` renders every article
  that draws from bot data and fails on a raw game mark, an `X` the bot could
  fill, or a fill missing its counter; `.claude/context/state/bonus-sweep-allow.json`
  lists the hits that are not the bot's to fill, each with its reason.
  Over 2,838 articles: before W24, 2,621 pages with a hit (21,311 marks,
  most of them footers quoting template names, and 335 X); after, 2 hits,
  both held below, with 104 accepted by the list.
- **Published** with the maintainer's go after a sandbox pass and a red/green
  change list each time, every edit built on the live text and guarded by its
  revid; local copies under `wiki/` hold the saved text. Pages using each
  changed module purged after its publish (`Module:PerLevel`: 2,417).
- **Held**, for the owner of the module: the Orion and Poppy Megafeather and
  Megafish footnotes (their data holds the step; `Module:Orion` and
  `Module:Poppy` are W28's while it runs), Tesseract's Beyond All Limits and
  Spelunking's page reads (same). Pictures the wiki lacks: GrimoireUpg52-54,
  Emporium Depth Charge Disposal, Emporium Optimal Optometry.

`format: true`: 20 new repositories, each a new exported file, and 18 new
`_customblocks` records; existing files gain keys only where a subject reads a
new fact. Not measured by a two-sided export. `renderer: false`: nothing under
`core/logic` changed and no rendered rule text moved.

Verified in `wt-W24`, which holds build 1.22 (`extract --version 1.22
--facts-only`: 150 records, 817 s, none refused). Touched test files and the
tests importing the changed modules (20 files): 277 passed, 24 skipped (build
1.20d, not in this checkout). The full suite was not run. `ruff` passes on the
95 changed Python files; `mypy` reports 1 error there, in
`repos/item/item_source_repo.py:131`, which W24 does not change (main's).
