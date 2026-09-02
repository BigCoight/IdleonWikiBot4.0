# The game's systems, and which of ours holds each one

**What this is for.** Nothing in this repository says what Divinity *is*. A
worker reads `god_info_repo.py`, infers a system from the field names, and is
usually right — until two systems share a word, and then it is confidently
wrong in a way nothing catches. This is the reference that stops that: what each
system is, **what it is not**, which of our sections and repositories hold it,
and which wiki page says so.

**Every claim here cites the wiki page it came from**, so a reader can check it
and a stale claim can be re-read rather than believed. Read on **2026-09-02**
against 5,217 pages of `idleon.wiki` — 2,813 articles, 396,485 words — cached
under `generated/cache/wiki-all/`.

**It is structural and never a transcription.** The wiki's prose is written by
people who did not write it for us. What belongs here is what exists, what it is
called, how it connects, and where our data maps; a paragraph of theirs belongs
on their page.

**An entry is written only where it is evidenced.** A system with no entry below
is one nobody has checked, not one that does not exist. Guessing here is worse
than a gap, because a gap gets filled and a guess gets believed.

---

## The pairs that get confused

This is the section the document exists for. **A system with a neighbour gets
its neighbour named**, because the failure is never "I could not find it" — it
is "I found the wrong one and it looked right".

The wiki carries exactly **five** disambiguation hatnotes across 2,813 articles,
and only one of them separates two systems. So this list cannot be taken from
the wiki wholesale; each pair has to be established, and the ones below are the
ones that have been.

### Companions are not Breeding

The one the wiki disambiguates itself, in a hatnote on each page:

```
Pets      {{Otheruses|Pet Followers|the Skilling System|Breeding#Unlockable Pets|Breeding}}
Breeding  {{Otheruses|the Skilling System|Pet Followers|Pets}}
```

|  | **Companions** | **Breeding** |
| --- | --- | --- |
| World | 1, Blunder Hills | 4, Hyperion Nebula |
| What | Pulled from Doggy the corgi; a free pull daily, recycled for Pet Crystals. The bonus is account-wide and always on once owned. | A skill. Incubate eggs to breed mobs, each with genetics; fight territory battles; forage spices for Cooking and Lab nanochips. |
| Class | — | Beast Master |
| Wiki | `Pets` (`Companions` redirects here) | `Breeding` |
| Ours | `CompanionDB` → `repos/misc/companion_repo.py` | `PetStats`, `PetGenes`, `PetUpgradeINFO`, `PetIDtoBundle` → `repos/world4/pet_repo.py`, `pet_stat_repo.py`, `pet_gene_repo.py`, `pet_upgrade_repo.py` |

**Why the word "pet" reaches both.** The wiki's page for the World 1 system is
titled `Pets` and `Companions` redirects to it, while the World 4 skill breeds
things the game also calls pets. Our tree separates them correctly — `pet_*` in
`repos/world4/`, `companion_repo.py` in `repos/misc/` — but neither name says
which system it belongs to, so the separation is invisible to a reader.

**Measured, and the trap for anyone joining the two tables.** `CompanionDB` has
**174 rows and 131 of them are ordinary monsters** — `Green Mushroom`, `Frog`,
`Slime` — because a companion is registered by `addNewMonster` like anything
else. `PetStats` marks **12** rows with `"_"` where monsters carry `"0"`, and
the two disagree in both directions: **163 `CompanionDB` ids are unmarked in
`PetStats`, and 2 marked ids (`Pet9`, `ratB`) are not in `CompanionDB` at all.**
Neither table is a subset of the other, and neither is a list of "things that
are not monsters".

### Royal Traps are not Egalitarian Traps

The wiki's other hatnote pair, and a much smaller one: two trap boxes one level
band apart (`Royal Traps` is level 48, `Egalitarian Traps` level 60). Both are
`TrapBoxRepo` rows. Recorded here only because a reader matching on the word
"traps" will find both.

### Not yet established

Candidates a reader should treat as unverified until somebody checks them:
Talents against Special Talents against Legend Talents (three separate systems
by the main page's own grouping); Worship against Divinity; Gaming against the
Arcade; Sneaking against Spelunking; Obols against Jewels; Territories
(Breeding) against Islands (Sailing). **None of these has been checked**, and
they are listed so the checking has somewhere to land.

---

## The worlds

The wiki groups almost everything by world, and so does `repos/`. The mapping is
close enough to be useful and loose enough to be worth stating.

| World | Name | Our directory |
| ---: | --- | --- |
| 1 | Blunder Hills | `repos/world1/` |
| 2 | Yum-Yum Desert | `repos/world2/` |
| 3 | Frostbite Tundra | `repos/world3/` |
| 4 | Hyperion Nebula | `repos/world4/` |
| 5 | Smolderin' Plateau | `repos/world5/` |
| 6 | Spirited Valley | `repos/world6/` |
| 7 | Shimmerfin Deep | `repos/world7/` |

World names are the wiki's, taken from the `world=` field of the `{{InfoSkill}}`
infoboxes below, which is where the game's own naming and the wiki's agree.

---

## The skills

**Twenty**, and this table is not a judgement: it is every page on the wiki
carrying `{{InfoSkill}}`, with the `world=` and `class=` the infobox states. A
skill has an unlocking class, which is the fastest way to place one.

| Skill | World | Class | Words on the wiki |
| --- | --- | --- | ---: |
| Mining | Blunder Hills | Warrior | 506 |
| Choppin | Blunder Hills | Mage | 576 |
| Smithing | Blunder Hills | Archer | 1,265 |
| Fishing | Yum-Yum Desert | Barbarian | 994 |
| Catching | Yum-Yum Desert | Bowman | 465 |
| Alchemy | Yum-Yum Desert | Shaman | 4,521 |
| Trapping | Frostbite Tundra | Hunter | 1,657 |
| Worship | Frostbite Tundra | Wizard | 1,674 |
| Construction | Frostbite Tundra | Squire | 3,132 |
| Breeding | Hyperion Nebula | Beast Master | 4,480 |
| Cooking | Hyperion Nebula | Blood Berserker | 3,745 |
| Laboratory | Hyperion Nebula | Bubonic Conjuror | 2,255 |
| Divinity | Smolderin' Plateau | Elemental Sorcerer | 1,757 |
| Gaming | Smolderin' Plateau | Divine Knight | 4,634 |
| Sailing | Smolderin' Plateau | Siege Breaker | 3,703 |
| Farming | Spirited Valley | Death Bringer | 3,977 |
| Sneaking | Spirited Valley | Wind Walker | 5,323 |
| Summoning | Spirited Valley | Arcane Cultist | 3,167 |
| Research | Shimmerfin Deep | — | 3,521 |
| Spelunking | Shimmerfin Deep | — | 4,632 |

`Research` and `Spelunking` state no class in the infobox; the field holds a CSS
class attribute instead, which is a fault on the wiki's page rather than a fact
about the game.

---

## The systems, by where the wiki files them

Taken from `Main Page`'s own `mainpage/FeaturesBox`, which is the wiki's
taxonomy rather than one invented here. **Our column is filled in only where the
mapping has been checked**; a blank is unchecked, not absent.

### Everywhere

| System | Wiki page | Ours |
| --- | --- | --- |
| Worlds, Classes, Bestiary, Bosses | `Worlds`, `Classes`, `Bestiary`, `Bosses` | `repos/enemy/`, `repos/npc/` |
| Quests & NPCs | `Quests` | `repos/npc/` |
| Special Talents | `Special_Talents` | `repos/talent/` |
| Dungeons | `Dungeons` | `repos/dungeons/` (7 repositories) |
| Colosseum | `Colosseum` | `repos/misc/colosseum_repo.py`; the six names are hand-held in `overrides/tables/colosseums.toml` |
| Cards | `Cards` | `repos/card/` |
| Guilds, Tasks & Unlocks, Upgrade Vault | `Guilds`, `Tasks`, `Upgrade Vault` | |

### World 1

| System | Wiki page | Ours |
| --- | --- | --- |
| **Companions** | `Pets` | `repos/misc/companion_repo.py` — **see the pairs section** |
| Stamps & Bribes | `Stamps` | `repos/world1/bribe_repo.py` |
| Orion | `Orion…Feather Enterprise` | `repos/world1/feather_repo.py`, `repos/world7/orion_upgrade_repo.py` |
| Statues, Star Signs | `Statues`, `Star Signs` | |

### World 2

| System | Wiki page | Ours |
| --- | --- | --- |
| Post Office | `Post Office` | `repos/world2/post_office_repo.py`, `post_office_upgrade_repo.py` |
| Poppy | `Poppy…Fish Pond` | `repos/world2/fish_pool_repo.py` |
| Alchemy's bubbles, vials, sigils | `Alchemy` | `repos/world2/bubble_repo.py`, `vial_repo.py`, `sigil_repo.py` |
| Obols, Island Expeditions, Weekly Battles, Killroy, Bonus Ballot | | `repos/weeklyboss/` for the battles |

### World 3

| System | Wiki page | Ours |
| --- | --- | --- |
| Construction | `Construction` | `repos/world3/building_repo.py`, `salt_lick_repo.py`, `refinery_cost_repo.py`, `atom_collider_repo.py` |
| Worship | `Worship` | `repos/world3/worship_repo.py`, `shrine_repo.py` |
| Prayers | `Prayers` | `repos/world3/prayer_repo.py` |
| Equinox | `Equinox` | `repos/equinox/` |

### World 4

| System | Wiki page | Ours |
| --- | --- | --- |
| **Breeding** | `Breeding` | `repos/world4/pet_*.py` — **see the pairs section** |
| Cooking | `Cooking` | `repos/world4/meal_repo.py` |
| Laboratory | `Laboratory` | `repos/world4/chip_repo.py`, `lab_bonus_repo.py`, `jewel_repo.py` |
| The Rift | `The Rift` | `repos/world4/rift_bonus_repo.py`, `rift_monster_repo.py`, `rift_task_repo.py` |
| Tome | `The Tome` | |

### World 5

| System | Wiki page | Ours |
| --- | --- | --- |
| Gaming | `Gaming` | `repos/world5/gaming_*.py` (4 repositories) |
| Divinity | `Divinity` | `repos/world5/god_info_repo.py`, `divinity_style_repo.py` |
| Sailing | `Sailing` | `repos/world5/artifact_repo.py`, `captain_bonus_repo.py`, `island_info_repo.py` |
| The Slab | `The Slab` | `repos/world5/slab_item_sort_repo.py` |
| The Caverns | `The Caverns` — 13,031 words, the longest article on the wiki | `repos/world5/hole/` |

### World 6

| System | Wiki page | Ours |
| --- | --- | --- |
| Farming | `Farming` | `repos/world6/seed_info_repo.py`, `market_info_repo.py`, `exotic_market_repo.py` |
| Sneaking | `Sneaking` | `repos/world6/ninja_item_repo.py`, `ninja_upgrade_repo.py`, `jade_upgrade_repo.py` |
| Summoning | `Summoning` | `repos/world6/summon_unit_repo.py`, `summon_upgrade_repo.py` |
| The Emperor | | `repos/world6/emperor_bonus_repo.py` |

### World 7

| System | Wiki page | Ours |
| --- | --- | --- |
| Spelunking | `Spelunking` | `repos/world7/spelunking/` |
| Research | `Research` | `repos/world7/research_grid_bonus_repo.py` |
| Sushi Station | `Sushi Station` | `repos/world7/sushi_repo.py`, `sushi_station_upgrade_repo.py` |
| Coral Kid, Coral Reef | `Coral Kid`, `Coral Reef` | `repos/world7/coral_reef_upgrade_repo.py` |
| The Clamworks, Minehead | `Minehead` | `repos/world7/minehead_upgrade_repo.py` |
| Zenith Market | `Zenith Market` | `repos/world7/zenith_market_repo.py` |
| Legend Talents | `Legend Talents` | `repos/world7/legend_talent_repo.py` |
| Bubba | `Bubba` | `repos/world7/bubba_upgrade_repo.py` |
| The Button, The Gallery, Multi Meritocracy | `The Button` | `repos/world7/button_task_repo.py` |

### Not tied to a world

`Gem Shop`, `Secrets`, `Vendors`, `Events`, `Achievements`, `Arcade`
(`repos/arcade/`), `Game Mechanics`, `Changelog`.

---

## How the wiki is built, which matters when reading it

- **Cargo holds the structured data**, in 23 tables. Each is stored from exactly
  one template — `Items` from `Template:InfoItem`, `Enemies` from
  `Template:InfoEnemy`, `NPCs` from `Template:Npc` — as a side effect of a page
  rendering. `Items` is read by 158 places, `ItemSources` by 137.
- **Scribunto holds the logic**, in 91 Lua modules, 8 of which query Cargo
  directly.
- **A `Data:` namespace exists** and already holds generated store pages.
- **The wiki still carries damage from 3.0's uploads**: 1,187 lines of dialogue
  with the commas stripped out, and values truncated by `str.strip("$$NEWLINE$$")`
  such as `starsign=eo` for Leo. Text on the wiki is not automatically right.
