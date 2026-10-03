# W16 residue: what is left after each table is drawn

Items a drawn table leaves open. Each names what reopens it and who acts.

## Handed to other tasks

| Page | Task | Carried with it |
| --- | --- | --- |
| `Events/Shop` | W20, which reads `archive/` and `archive-old/` | Published by W16: `Module:EventShop/data.json`, `Module:EventShop` (`p.shop`), `Data:Event Shop Notes` (44 notes: each Source cell word for word, More Storage on Storage Chest's, two "Works like Sacred Methods Pack" lines, two picture names, one typo correction) and seven pictures (Noble Sluggo, 6 Star Cardifiers, Elegant Ribbons, Fishmaxxing, Dough Roller, Bejeweled Ladle, Boat Discount). The drawn table is on `User:BigCoight/sandbox/Events/Shop`; the article is untouched (revision 93674). Code: `subjects/event_shop.py`, `tests/test_wiki_event_shop.py`; decisions in `decisions/drawing_hand_written_tables.md` (price history on hover, More Storage as a note, description additions as a line). |
| Killroy's Slaughterhouse (Skull Shop, Room Upgrades, Killroy Prime) | W22, after the Architect's Task 14 | The maintainer's answer for the Skull Shop: drawn as `Module:GameTable` cards (W13's board standard), all 20 offers, grouped by unlock. |

## To file as tasks

| Item | Found on |
| --- | --- |
| Skeleton Rune: its page, with a note that it spawns in Chillsnap only, and its icon | Dungeon subpages |
| The Gem Shop writes a card pack's source name in capitals ("SPIRIT CARD PACK") | Spirit Card Pack |

## Not this task's, reported

| Item | Owner |
| --- | --- |
| `Module:ItemBox` raises a Lua error on Bleach Logs | W13 |
| Nine dungeon variant bosses need the difficulty rule (`DungMobs` health times `_GenINFO[5]`) | Open |
| The Ice Dollar Store has no source | Open |
| Cards whose first-star requirement is 1.5 give 2.5 copies on a border pull | Open question |
| Neyeptune's credits are 0 in the game's row | Open question |
| mypy: 80 errors in 7 files this change does not touch | Baseline |
| Bubba Bonus 1-7 have no picture on the wiki, and none was ever uploaded; the game's icon for them is not identified | W6 |
| Demented Emperor Opal and Bramble of the Emperor (anvil tab 7, recipes 23 and 24): nothing in 1.22's code unlocks them; both fall under the Emperor embargo | Open |
| Each Spelunking node shares its game name with a `SpelunkingCard<n>` entry whose drop list is the loot (bones, dust, Tempest gear, Tach0) and the node itself at 1 in 1; the node pages show only the node's card, by `id=` | Open question |
| `File:Grandfrogger Walking.gif` was deleted by a script on 2023-02-02 with no reason; the bot's cut is not uploaded over it | Maintainer |
| Pictures with no game asset by their name: Dream Upgrade 13-14, Sailing Ship Tier 7, Shiny Genetics, Fractalfly, Evertree, Litterbug Card, Wavey Wayne.gif, Ancient Seaweed Card, Blue Gigafrog Card, Dungeon Frog Card, four "(Dungeon)" items, four Sailing artifacts (Enigma Fragment, Fang of the Gods, Me First Dollar, Nomenclature); Forlorn, Rotting and Vengeful Grandfrogger Walking.gif; Skeleton Rune icon (its sheet cuts only a death) | Open |
| Golden Giftmas Box has no page | Open |
| `Data:SourcesGenerated` pages: left alone at the maintainer's word | Maintainer |
| Brain Coral's bonus shows "+X LVs": the screen fills it with the whole Grind Time total, so the coral's own 10 per level is not readable on its own | Open |

## Not mine: Module:Spelunking/data.json's upgrades differ from a fresh build

Since main's merge (W22/W23), a fresh build splits each Spelunking shop
upgrade's running-total line out of its description (`totalBonus` gains
"You've found # of these so far.", "which is currently ^! Total Bonus: ...").
The live data predates it. W16 published only its own `pageReads` key on top of
the live data (revision after 99470), so that change is still unpublished:
the task that made it publishes it with its module.

## The wiki's own, though the catalogue gives a repository

- **Twitch Prizes**: rewards bought with a streamer's channel currency, outside
  the game; no list of them is in the game.
- **Game Mechanics Stats**: the wiki's prose on what each stat feeds, laid out as
  a table; nothing in the game lists it so.
- **Minigames' Bonuses** (parked): the game adds each slot's level raw where the
  bonus applies (+1 a level; the Vault one as `1 / (1 + level / 100)`), across a
  dozen formulas and no one rule; the short names (DMG, COIN, ...) are not in
  the code. Its Gameplay tables are the wiki's account of the darts game.

## Random Events' drops still store through Sources/datarow

`ItemSourceData` (the new item-source route) holds no random-event drops, so
`Module:RandomEvents` emits each drop's `{{Sources/datarow}}`, as the article
did, or the items' pages would lose the source. When the item sources carry
`RandomEventRewardRepo`, the module drops those calls. The event's extra
rewards ("Additional Rewards") are rolled in code with no repository and stay
hand-written.
