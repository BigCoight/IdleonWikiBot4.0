---
task: 108
bump: minor
format: false
renderer: false
---
- **The gold ball shop is a Cargo table**, and the Arcade article's list reads
  from it. The hand-written table had drifted three ways: it listed **67 of the
  game's 72** and missed `% Refinery Speed` outright, it marked **eight of a
  rotation's nine**, and its *"more expensive"* note sat on the six bonuses
  costing 139,478 and on **none of the five costing 216,306**, which are the
  dearest in the shop. The note is replaced by the figure.
- **`Module:NumberFormater`, taken from the game's own display code**, so a
  number on the wiki is abbreviated the way the game abbreviates it rather than
  by a rule somebody invented. `Chancedisplay` now borrows it: a denominator is
  a count of attempts, so it reads `1 in 66.7 B` rather than
  `1 in 66,700,000,000`, and a millionth is `1 E-4%` rather than a row of zeros.
  What stays in `Chancedisplay` is what makes a chance a chance — the inversion,
  the rare marker, the sort value, the text-only span.
- **Three faults the render found and the code did not.** `tostring` writes a
  small float as `2e-06`, whose digits read as `206`, so **a millionth displayed
  as two hundred and six**.
- **A price is not abbreviated.** Costs are written with separators rather than
  through `{{Numdisplay}}`, which turns 284,977 into `285 K` — right for a bonus
  you read past, wrong for a price you save up for.
- **A card does not repeat the level cap.** Every bonus in the shop stops at
  100, so a rotation saying it nine times says nothing nine times; `MaxLevel`
  stays in the Cargo table for a page that wants to state it once.
- A row with no `Ordering` is skipped: saving the module leaves one empty row
  until the next recreate, and drawing it would put a blank line and a red
  picture link in the middle of the shop.
- **The `/sandbox` copies are gone from the folder.** They carried the
  comparison that found the three formatter faults; both modules are published
  and verified now. **The Title Case guard was right to refuse them** rather
  than being widened to let them through. They remain on the wiki — deleting a
  page is not something this bot does.

Written by the architect at merge: the branch carried no fragment, as 106's did
not.
