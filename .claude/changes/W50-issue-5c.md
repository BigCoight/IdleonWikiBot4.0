---
task: W50
bump: minor
format: true
renderer: false
---
- **Cooking's ribbon hovers carry their numbers**: the Cooking data page's
  ribbon `values` gain `emperorMulti` (1.2, what the Emperor text's `}`
  stands for) and `jellyAmount` (5, the Jelly text's `{`), from the new
  `CookingRibbonRepo.bonus_values`. `Module:Cooking` fills the two marks: the
  multiplier with two decimals, as the game's multiplier notation writes it.
- **The item tooltip shows a recipe and sources**: `Module:ItemDetails` adds a
  Recipe row (a recipe's own materials, from `ItemRecipeSteps`) and a Sources
  row (three sources in the infobox's order, then "and N other sources", from
  the new `Module:ItemSources` `p.brief`), and writes a card's bonus with every
  star tier in place of its mark. `Template:ItemDetails/tooltipbox` draws the
  two rows.
- Five game texts whose mark takes no number a page can give are published as
  written and asked on the developer question list.
- Tests ran in the worktree against the main checkout's 1.22 extract. The
  touched test files pass; the whole suite was not run.
