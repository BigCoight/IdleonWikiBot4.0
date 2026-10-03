# Tables whose rows live in a module call or a notes page

Measured 2026-10-03 on the live wiki. Two ways a table can look drawn from data
while its rows are kept by hand: the article's `#invoke` carries them as
arguments, or the table's notes page fills its data columns. The inventory
(`w6_inventory.py`) counts any `#invoke` table as drawn, so it missed both.

## Module calls that carry rows in their arguments

Found by counting top-level named arguments on every article's `#invoke` (8 or more).

| Page | Call | Typed in the call |
| --- | --- | --- |
| The Caverns/Underground Overgrowth | `Caverns\|collectibles` | `page:` and `image:` for 40 collectibles, and a `before:` divider |
| The Caverns/Glowshroom Tunnels | `Caverns\|lampWishes` | `Buff` and `Notes` for 12 wishes |
| Underground Overgrowth, Shallow Caverns, Glowshroom Tunnels | `Caverns\|monumentRewards` (3) | `Buff Type` and `Can Appear At` for 11 rewards each |
| The Caverns/Shallow Caverns | `Caverns\|braveryLines` | parts and foes of the dialogue |
| Alchemy/Power, Quicc, High-IQ, Kazam Cauldron/Chart | `BubbleGraph\|render` | each bubble's `x1`, `x2`, one call per bubble (`BubbleGraph` is an editors' module) |

`ItemRows|rows` on the Dungeons pages carries options only.

## Notes pages that fill data columns

`.claude/scratch/notes_fields.py`: every `{{…Note}}` call on every `Data:… Notes` page, counting the
parameters that are not editors' fields (`note`, `link`, `picture`, `table`, `row` and the like).
A count is a lead, not a verdict: each field is either a game fact the bot should draw
(the table leans on its notes), or the wiki's own (it stays).

| Data-like fields | Notes | Page | Fields |
| ---: | ---: | --- | --- |
| 331 | 332 | Data:Farming Notes | `[('crop', 330), ('column', 1)]` |
| 145 | 142 | Data:Area Notes | `[('id', 140), ('x', 2), ('y', 2), ('field', 1)]` |
| 81 | 49 | Data:Dungeon Items Notes | `[('world', 48), ('achievement', 32), ('column', 1)]` |
| 80 | 62 | Data:Dungeon Notes | `[('pass', 39), ('wazam', 36), ('boss', 4), ('column', 1)]` |
| 50 | 57 | Data:Caverns Notes | `[('approve', 28), ('description', 6), ('challenge', 6), ('display', 5), ('reject', 5)]` |
| 48 | 45 | Data:Breeding Notes | `[('territory', 26), ('egg', 11), ('from', 4), ('normal', 3), ('shiny', 3), ('column', 1)]` |
| 35 | 35 | Data:Bonus Ballot Notes | `[('type', 34), ('column', 1)]` |
| 35 | 23 | Data:Guilds Notes | `[('rotates', 20), ('task', 13), ('column', 1), ('form', 1)]` |
| 33 | 31 | Data:Skilling Notes | `[('wikiName', 29), ('area', 3), ('column', 1)]` |
| 24 | 23 | Data:Equinox Notes | `[('unlocks', 14), ('dream', 7), ('reward', 2), ('column', 1)]` |
| 17 | 20 | Data:Dungeons Notes | `[('unlock', 12), ('item', 4), ('column', 1)]` |
| 16 | 22 | Data:Tome Bonus Notes | `[('bonus', 15), ('column', 1)]` |
| 14 | 30 | Data:Alchemy Notes | `[('colorName', 13), ('column', 1)]` |
| 13 | 30 | Data:Worship Notes | `[('totem', 8), ('speed', 4), ('column', 1)]` |
| 13 | 12 | Data:Laboratory Notes | `[('effect', 3), ('raw', 3), ('cost', 3), ('next', 3), ('column', 1)]` |
| 11 | 12 | Data:Gaming Notes | `[('plant', 9), ('column', 1), ('raw', 1)]` |
| 11 | 6 | Data:Random Events Notes | `[('event', 5), ('task', 5), ('column', 1)]` |
| 10 | 10 | Data:Legend Talents Notes | `[('description', 9), ('column', 1)]` |
| 9 | 17 | Data:Skill Mastery Notes | `[('display', 9)]` |
| 9 | 9 | Data:Weekly Battles Notes | `[('description', 5), ('also', 2), ('column', 1), ('raw', 1)]` |
| 7 | 7 | Data:Coral Reef Notes | `[('coralName', 4), ('column', 1), ('effect', 1), ('coral', 1)]` |
| 6 | 6 | Data:Construction Notes | `[('type', 5), ('column', 1)]` |
| 5 | 22 | Data:Arcade Notes | `[('reward', 3), ('column', 1), ('amount', 1)]` |
| 5 | 12 | Data:Card Pack Notes | `[('card', 3), ('column', 1), ('set', 1)]` |
| 5 | 5 | Data:Tesseract Notes | `[('bonus', 3), ('column', 1), ('max', 1)]` |
| 5 | 5 | Data:Classes Notes | `[('task', 4), ('column', 1)]` |
| 4 | 31 | Data:Killroy Notes | `[('header', 3), ('column', 1)]` |
| 4 | 7 | Data:Grimoire Notes | `[('bonus', 3), ('column', 1)]` |
| 4 | 6 | Data:Event Shop Notes | `[('also', 2), ('column', 1), ('description', 1)]` |
| 4 | 5 | Data:Minehead Notes | `[('effect', 3), ('column', 1)]` |
| 4 | 4 | Data:Multi Meritocracy Notes | `[('buff', 3), ('column', 1)]` |
| 4 | 4 | Data:Gallery Notes | `[('type', 3), ('column', 1)]` |

First reading, to be checked against the game in W24:

- **Likely the wiki's own, stays**: Farming `crop` (crop names are not in the game, decision 484),
  Area `id`/`x`/`y` (hand-placed map positions), Skilling `wikiName`, Alchemy `colorName`.
- **Likely game facts carried by hand**: Dungeon Items `world` (48) and `achievement` (32), Dungeon
  `pass` (39) and `wazam` (36), Breeding `territory` (26) and `egg` (11), Bonus Ballot `type` (34),
  Guilds `rotates` (20) and `task` (13), Equinox `unlocks` (14) and `dream` (7), Tome Bonus `bonus`
  (15), Dungeons `unlock` (12), Laboratory `effect`/`cost`/`next`, Random Events `event`/`task`,
  Legend Talents and Weekly Battles `description`.
