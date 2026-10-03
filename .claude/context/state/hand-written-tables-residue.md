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
| Bubba Bonus 1, 2, 4, 5, 6 and 7 have no picture on the wiki (`Module:Bubba`'s bonuses table, drawn before this task) | W6 |
| Brain Coral's bonus shows "+X LVs": the screen fills it with the whole Grind Time total, so the coral's own 10 per level is not readable on its own | Open |

## Laboratory Mainframe board (in progress, 2026-10-03)

Traced in 1.22's bundle:

- Pictures: `LabBG.png` (background), `LabBGa0/1.png`, `Prism.png` (the start),
  `LabBonus<i>.png` per node (`LabBonusB0.png` its frame), `ConsoleJwl<i>.png`
  per jewel, `LabLine.png` (connection lines), `LabSc.png`/`LabScB.png`.
- Placement: a node's image x is `LabMainBonus[i][1] - 38 + 6 - scroll`, a
  jewel's `JewelDesc[i][0] - 34 - scroll` (`_GenINFO[88]` is the scroll).
- Connection range, `Labb("Dist", "Gem"|"Bonus", i)`: jewels 9 and 19 are 80,
  21-23 are 100, nodes 8 and 13 are 80; every other is
  `floor(80 * (1 + (MainframeBonus(109) + MainframeBonus(13)) / 100) + ...)`,
  80 with no bonus. The repositories' `reach` column (90) is not this.
- Hovering jewel 5 (Sapphire Rhombol) draws a 150 px circle (stroke 3,
  colour 0x0099CC): its line-width radius.
- Decision: circles as the game draws them; name on hover linking to the row;
  the game's own pictures uploaded fresh.

## Not mine: Module:Spelunking/data.json's upgrades differ from a fresh build

Since main's merge (W22/W23), a fresh build splits each Spelunking shop
upgrade's running-total line out of its description (`totalBonus` gains
"You've found # of these so far.", "which is currently ^! Total Bonus: ...").
The live data predates it. W16 published only its own `pageReads` key on top of
the live data (revision after 99470), so that change is still unpublished:
the task that made it publishes it with its module.

## Portal Requirements: parked, needs a reader of the scenes' portal actors

`MapRepo` holds each map's monster, crowd limit (`max_on_screen`, the wiki's
mobAmount), portal requirements and transitions. The game checks a portal's
requirement by its place in the map's list (`KillsLeft2Advance[map][portal]`,
`MapDetails[map][0][portal]`); which portal is which is the portal actor's own
number in the scene, and `MapPlacedActor` carries no actor attributes. A reader
of the scenes' portal actors (their number and destination) is what draws the
table. Seen on the way: Froggy Fields' one requirement is 25 where the wiki has
15.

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
