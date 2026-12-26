---
task: divinity-link-sources
bump: minor
format: false
renderer: false
---
- `DivinityLinkSourceRepo`: every source that gives a god's link bonuses without the link (King Doot, Pocket Divinity, the Coral Kid's volcano, the Divine Design square, the Gem Shop's Snehebatu Link, Polytheism), from the game's two link rules run on an account holding each alone: which major and minor bonuses it gives, to one character or all. Drawn by `Module:Divinity` as `linkSources`.
- New facts: `divinity_link_rules`, `divinity_minor_reads`, `coral_kid_volcano`, `pocket_divinity_rules`.
- `DropAverageRepo` and `Module:Mechanics`' `dropRate`: a calculator of the drops a kill gives at any drop rate, its formula checked against `DropOdds`.
- Found: the volcano's Minor Link Bonus compares the chosen god's row with a bonus index, so choosing Omniphau gives Goharut's; `DropOdds` has no maximum.
