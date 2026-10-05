---
task: W32
bump: minor
format: true
renderer: false
---
- **Bonus lists by name, from the game's stat formulas.** `StatBonusRepo`
  reads each stat's formula and resolves every term to the game rows it reads;
  `Module:Bonuses/data.json` publishes every bonus (its system, page, the
  game's text and its curve) and every stat's list, and `Module:Bonuses` /
  `{{BonusModifiers}}` draw them: by stat, by name, by system, grouped by world
  and family, with places that add (a dungeon, a world, a cavern) in sections of
  one table and places that replace the stat in their own. The 32 hand-written
  bonus tables (`Template:Skillingbonus/*`, Drop Rate, Coins, 3D Printer and
  the rest) are now these lists; what the game does not state is a TableNote on
  the page's notes page.
- **Each repository row holds its bonus curve.** `BonusCurved` gives 49 models
  a `bonus_curve` (with `second_curve`, `dollar_curve`, `passive_curve`,
  `blessing_curve`, `curse_curve` or `mark_curves` where a row has more marks),
  built from the game's formula columns or the fill repository beside it; the
  lists and every system's own page read the one field.
- **New curve kinds.** `LevelCurve` adds the game's `intervalAdd`, `add` with an
  x2 (`addRising`), the falling `add` (the game's `reduce`), `decayMulti`,
  `addDecay`, a Sneaking charm's stat (`charm`: `min(x1 + x2·L/(50+L), x2) +
  x2·L/(900+L)`), and `round = "down"` for a value the game floors (a shrine's).
  `Module:PerLevel` writes each, and the GameCalculator gadget computes each.
- **Counter boxes.** A table row whose fills count something other than the
  level (a card's tier, gems collected, Emperor awards) gets a box for it
  (`Module:GameTable`'s `data-gt-counter`), and the gadget computes those fills
  from it.
- **Systems' own pages drawn per level.** Cards (per tier), Stamps (a new
  `Module:Stamps`), the Caverns' measurements, jars and monument rewards,
  Farming's land ranks and stickers, the Post Office's boxes, Research's grid,
  the Spelunking shop, Sneaking's gemstones and charms, the Big Fish's advice,
  the Emperor's rewards by times awarded, Divinity's gods (link bonuses by
  Divinity level, blessings by level with their price), the Dungeon and Flurbo
  passives, and the nine shrine articles. An audit of the systems' own pages
  against the lists went from 1131 values agreeing to 1823, and from 756 drawn
  without a per-level value to 61.
- **Code facts.** `dungeon_passive_caps` (Dungeon passives to 100, Flurbo to 50)
  and `divinity_blessings` (what each god's blessing is paid in, and its most
  level). The `stat_formulas` fact now gives a branch the statements its
  function computes before its branches where the branch reads their total:
  the skills' AFK gains read the shared total (`AFKgainzzALL`) every skill but
  fighting adds, and the 53 rules that read such totals carry them.
- **Fixes to the lists.** A term's row is found at its index in the game's
  table, placeholders counted (32 of 147 lists had rows one place early, as
  Stealth's Looting Ambition for Way of Stealth); the Lamp's `LampBonuses(t, i)`
  is wish `4 + 2t`; Sneaking charms are read by their number through
  `NinjaBonus`, which the stat still descends into; a god's link bonuses are the
  row its bonus index names, so each list row names the god that grants it; a
  shrine's save readout is cut and its value floored; `FlurboShop(k)` is the
  Flurbo shop's passive `k`, not a shop item. The skills' AFK lists went from
  about 11 bonuses to about 88 each.

Tests: the touched test files only, in the worktree with 1.22's sections and
regenerated code facts. The whole suite was not run.
