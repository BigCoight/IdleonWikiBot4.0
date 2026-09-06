---
task: 106
bump: patch
format: false
renderer: false
---
- **An amber icon is held to a height, not a width.** The files are uploaded at
  twice the game's size, so an icon left to itself drew 60 pixels wide and
  towered over the sentence it sat in. The five tiers are 27 pixels tall and
  between 27 and 30 wide, so height is the dimension that makes them agree.
- **Both figures in the Cost column say what they are.** They are the price with
  nobody behind them, so they read `Base unlock` and `Base level 1`, and the
  column says what a real player's discounts do to them.
- **`p.store` never passed `filled`.** Task 104 publishes it, the store template
  declares and stores it, and `p.shop` reads it — but nothing carried it between
  the data page and the template, so **every mark on the page was still the
  placeholder**. 104's work was reaching the wiki and stopping one hop short.

Written by the architect at merge: the branch carried no fragment, and a
`wiki/` change is still a release entry — 103's was.
