# Card drop chance, card source rows, Cooking Mastery and Spelunking bonuses

## Measured, 2026-10-13 (1.22, live wiki)

- A card's chance (`CardDropChanceRepo`) was the highest of every source but
  card packs. Against the card's own monster's drop row: 182 of 273 cards
  agree, 8 change (Frog, Jungle Logs, Frost Flake, Mamooth, Snowman,
  Thermister, Neyeptune: the dungeon's 1 in 100 over their own; Amarok: the
  `GrasslandsBoss` table's 1 in 22.2 over its own 1 in 25), 83 have no own
  row (15 dungeon cards, 12 fish, 6 Spelunking, Bug14, the Giftmas card from
  `SummerEvent2`, Boss6B/6C whose tables `MonsterDropRepo` leaves out, and 46
  with no source).
- Two card source rows are unnamed: Amarok Card's `GrasslandsBoss` (a drop
  table no code string names) and Efaunt Card's `EfauntArm` (a monster the
  game names "Error"). 37 dungeon rows on cards carry no chance.
- Cooking Mastery: a meal's multiplier from yellow points is `BonusMultiCook =
  1 + L/(L+5)`; six pink flavours (`RandoListo2[9]`: SALTY, SPICY, SWEET,
  SMOKY, SOUR, SAVORY) give `RandoListo2[8][i]` (200, 1, 30, 10, 2, 20) per
  level; ranks unlock at `RankREQcook` 0 1 5 10 25 100 150 250 500. No
  repository read any of it.
- Spelunking: `StatBonusRepo` has EXP, Efficiency, POW and Amber Gain; Speed
  (`Spelunk("SpelunkingSpeed")`) has no stat.

## The maintainer's answers, 2026-10-13

1. **A card's chance is its own monster's drop row; where it has none, the
   highest other source that is not a card pack, labelled with that source.**
2. **The label is data**: the item data page carries the source's name, in a
   new CardData column (the maintainer runs Recreate data once).
3. **The two unnamed rows are named for their boss and the part**: "Amarok
   (boss drop table)", "Efaunt (arm)".
4. **This task changes `CardDropChanceRepo`, the item source rows (a dungeon
   row's card chance, the two names, the card's monster row first) and
   `MonsterDropRepo` (the Boss6 tables).**
5. **Cooking Mastery is built here**: a repository and facts, a Cooking
   subject table, and a section on `Cooking`.
6. **Spelunking gets five lists**: EXP, Efficiency, POW, Amber Gain, and a new
   Spelunking Speed stat; a one-off edit adds the section to the article.

## The maintainer's answers at the publish plan, 2026-10-13

7. **The combined Cooking Mastery calculator is built here**: a box per
   flavour level and the five quantities the EXP flavours multiply by.
8. **Spelunking's section is `{{Skillingbonus}}`**: its five lists and the
   General Skill Boosts tab, as other skills show.
9. **`Module:ItemExtras/data.json` moves to 1.22** to carry the card label;
   only its card rows change.
10. MonsterDropRepo is not changed: it leaves out Boss6, Boss6B and Boss6C on
    purpose (no fight rolls them); their cards fall back to the Emperor's
    Boss6A list, labelled.
