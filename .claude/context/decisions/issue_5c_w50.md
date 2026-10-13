# Tooltip marks filled with numbers, and the item tooltip's recipe and sources

## Measured, 2026-10-13 (1.22, live wiki)

- Of the 2,894 articles calling a bot data module, rendered with their
  tooltips, the bare game marks a reader sees are: the Cooking ribbon header
  hovers (`}x` and `+{%`, 2 marks, 1 page), and five game texts whose mark
  takes no number a page can give (Dungeon Loot Dice `Rank 10{`, Damaged Cog
  `LV of 75{`, the premium hat reset `{1 all stat`, Blood Berserker's
  enhancement ending `{`, Maestro's enhancement `which is }%`). Every other
  subject module is clean.
- The ribbon marks take: Emperor `}` = 1 + the Emperor set's bonus (20) / 100
  = 1.20; Jelly `{` = the Jelly Operator bonus amount (5).
- `{{ItemDetails}}` is the hover of every `{{ItemDisplay}}`. A recipe's own
  materials are `ItemRecipeSteps` rows at indent 0; the sources are the
  infobox Source line's rows (`Module:ItemSources`). Drafted with three
  Cargo queries a tooltip more: Gem Shop (211 tooltips) Lua 1.40 to 1.60 s,
  post-expand 1.49 to 1.57 MB; Smithing (181) Lua 2.52 to 2.97 s, 0.67 to
  0.78 MB.
- A card's tooltip drops the mark from its bonus (`+ Base HP`) and lists the
  star tiers in a Value row (`12/24/36/48/60/72/84`).

## The maintainer's answers, 2026-10-13

1. **The ribbon texts are filled by `Module:Cooking`.** The data page keeps
   the game's sentences and carries the two numbers beside them.
2. **The five texts whose mark takes no page number are published as the game
   writes them**, and asked on the developer question list.
3. **A card's bonus carries every star tier in the sentence**
   (`+12/24/36/48/60/72/84 Base HP`) and the Value row goes. A stamp's bonus
   is unchanged: its number depends on the stamp's level.
4. **The Sources row names three sources in the infobox's order** (drops
   first, the item's own order), then `and N other sources`; a fourth source
   is named rather than counted.

Defaults not overruled: a crafted item's Sources row keeps its anvil source
beside the Recipe row; numbers in a tooltip are Numdisplay's short form only,
since a hover cannot hold another hover.

## Bonus pictures (relayed request), 2026-10-13

Measured: 458 bonus rows drew no picture. None were cauldron bubbles; 80 were
vials (`VialsBubble<n>.png`, a name the wiki does not use). The game has no
per-vial art: it draws `aVials<level>`, the vial's item 22 px lower, then
`aVialsOverlay<level>`.

The maintainer's answers:

1. **A vial's picture is layered in `Module:Bonuses` with CSS**: the game's
   level-1 bottle and glass (uploaded once as `Vial Bottle 1.png` and `Vial
   Overlay 1.png`) and the vial's item, centred in the bottle's round body.
   The data page carries the item as `vial`; a new vial needs nothing more.
2. **The other missing pictures are surveyed and fixed too**: the wiki's own
   naming where it already holds the art (Sushi Station, Sneaking charms and
   gems, Legend Talents, Sigils, Lab chips); names differing only in case or
   punctuation, and file redirects, count as held; hand-checked aliases where
   the wiki holds the same sprite under another name; 21 uploads from the
   game's sprites (10 Divinity gods, 8 meals under their 1.22 names, one
   talent, the vial bottle and glass).

Left without a picture: Star Signs and Bribes (no art in the game), the
Research grid (no per-bonus art found), Royal Armory upgrades 70 to 80 (the
game's icon list stops at 69; asked on the developer list), and the Gaming
Mutation upgrade.
