# Sections in GameTable, and the Issue #4 subject fixes

Answers of 2026-10-12, from the question round.

## 1. One function, two ways in

`T.sections(frame, spec)` draws groups as a picker and one collapsible
section each (the Justice shape). The existing `sections` layout option
(`drawSplit`) takes `picker`, `collapsible`, `collapsed`, `image` and `count`,
and draws through the same function.

**Why:** a subject laid out from its data page (Vendors by shop) gets the
shape from `Module:<Subject>` with no Lua; a module building its own groups
(Justice's cases by NPC, with sets and notes) calls the function. One code
path keeps the two identical on the page.

## 2. The section head replaces the group's heading

A section has no wiki heading of its own. Its head is the title, and its `id`
is the anchor the old heading had (`===Blunder Hills===` → `Blunder_Hills`),
so links such as `[[Vendors#Blunder Hills]]` keep landing. The picker serves
as the contents. `heading=<level>` keeps a real heading where an article
wants its contents lines.

**Why:** the picker and a contents line per group repeat each other; the
anchor keeps every existing link working.

## 3. The editor template is an open/close pair

`{{Section Box|name=|image=|count=|collapsed=}}` … `{{Section Box/End}}`, and
`{{Section Picker|<name>|<name>|…}}` for the cards. The titles were free on
2026-10-12.

**Why:** content between the two calls is plain wikitext; a table inside keeps
its own pipes, where a `content=` parameter would need `{{!}}` throughout.

## 4. The subject fixes may build repositories and code facts

Granted for what the nine items need: Tome leaderboard thresholds, Trench layer
efficiencies, Minau measurement formulas and Summoning max levels where the
existing repositories lack them, the recipe-unlock requirement per item, and
`VendorRepo`'s prices and stock where short. Each is listed with its code line
here when built.

## Measured for the survey (2026-10-12)

- Live: `Module:GameTable` 103618, `Template:GameTable/styles.css` 102964,
  `Module:Caverns` 103844 (Eleven: two link targets, nothing in Justice),
  `Template:Caverns/styles.css` 103643 (169 lines, all `cj-`), the gadget 102951
  (main's copy less the collapsed-block opener).
- Longest grouped lists over 4,047 articles: Quests/dialogue (NPC blocks already
  in `mw-collapsible` divs), Cards 13, Spelunking 10, Vendors 9 (6–27 rows),
  Worlds 7, Armor 6, Gem Shop, Premium Armor, Quest Items, The Button and
  Weapons 5. No article splits one table by 3 or more heading rows.

## 5. The rollout: Vendors, Quests/dialogue, Cards, Spelunking tunnels

Each converted with its own go. Vendors is rebuilt from the game's code as a
subject sectioned by shop (the vendor's picture on each); Quests/dialogue's
hand-wrapped NPC blocks become Section Boxes with a picker per world; Cards'
13 sets and Spelunking's 10 tunnels become sections.

**Why:** the four longest grouped lists on the wiki (scan of 4,047 articles,
2026-10-12). Vendors' hand tables keep their own caption and toggle inside a
section, two toggles; rebuilding from code removes it.

## 6. The Tome's nametag resets are the code's dates

The game counts resets as `floor(GlobalTime / 2628e3)` (2,628,000 s). The table
lists the interval before today's and the next 12, each dated interval ×
2,628,000 s in UTC. The editors' table put interval 682 at 2026-10-15; the code
puts it at 2026-10-18.

## Sandbox pass (2026-10-12)

`User:BigCoight/sandbox/Sections` (103919+), drawn by `Module:GameTable/sandbox`
103912 and `Module:Caverns/sandbox` 103914: 43 sections, 0 errors; at 375 px no
section overflows; on desktop each table fills its section. Justice through the
function: 17 picks, 107 rows, 37 Nothing, 269 of 270 cells identical to live
(the 270th a `<math>` marker the console cannot expand). The skin wraps a table
in `content-table` divs, so section rules use descendant selectors.

## 7. Vendors from the game's code

- Each shop reads the game's name for its map (`YumYum Grotto`, not the
  editors' `Yum Yum Grotto`).
- One `{{#invoke:Vendors|shop}}` replaces the world blocks: a picker of the
  nine vendors and a section per shop (No., Item, Buy Price, Daily Stock).
- Values are the game's base: the price is `BuyPrice`'s `4 × sellPrice`
  before the price bribe (`GetBribeBonus("2")`), the stock before
  `ShopQtyBonus`. The page's intro and Ez Access text stay.

**Why:** the maintainer, 2026-10-12. The nine shops' item counts on 1.22 equal
the live hand rows (26, 14, 21, 13, 23, 17, 9, 13, 13).

## 8. Recorded on the way

- Research shapes: every card reads the screen's line, the two EXP shapes too.
- Recipe From shows on every craftable item, `Start of the tab` included.
- Breeding's `BRuh` is named as the game's placeholder: no column marks it
  (every territory row has `Filler` in columns 5–7).

## 9. Published (2026-10-12)

Sections in GameTable and the three editor templates; Justice, Vendors,
Quests/dialogue (27 NPCs), Cards (13 sets) and Spelunking (10 tunnels) drawn
with them. Subject fixes live: Research shapes, Breeding's BRuh, the Tome's
resets, the Trench layers, item XP, Recipe From, Vendors from code, Minau's
multiplier boxes (17). Summoning's max levels were already live. The
calculator boxes could not be exercised in the browser pane (its scripts stall
while hidden); the formulas are checked in the tests.
