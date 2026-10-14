# The Pet Mart pages

The tournament shop on the wiki: how it works, and its history. Numbers are
global across this directory. Measured on build 1.22 and the server reading
of 2026-10-14 (shop day 238).

## What the game says

**766. The client holds no Pet Mart price rule and no pool.**
- The server's `_TOURNAMENT` document sends each slot's companion (`I`), base
  price (`B`) and price (`A`); `getShopData()` zips them. The client draws
  `A`, draws `B` beside it where they differ, and shows a discount badge
  (`TournyPetDiscount0` to `4`) where `round(A / B * 100)` is 90, 85, 80, 70
  or 50.
- Today's five shop base prices equal the editors' `petMartPrice` on
  `Data:Companion notes` on 5 of 5; that list stays the editors'.
- Pet Mart+ (the level-ups, `LI`/`LB`/`LA`) is priced from `CompanionDB`
  column 8 (`upgradeCost`): 5 of 5 today.
- The screen shows Pet Mart+ in place of the shop when the player owns all
  five offered companions and holds 50 or more companion entries
  (`getCompanionInfoMe().length`).

## Pages

**767. Two pages: `Pet Mart` and `Pet Mart/History`.** *(The maintainer,
2026-10-14.)* The game and the wiki both call the shop Pet Mart; the history
is a subpage, as `Events/Shop` sits under Events. `Tournament Shop` redirects
to `Pet Mart`.

**768. The pool shown is what the recorded history has seen.** *(The
maintainer, 2026-10-14.)* Each companion with the base price the server sent
and the first day it was seen. It grows with the history. The editors' list
on `Data:Companion notes` is not read: a notes page is not a data source.

**769. Pet Mart+ is on both pages.** *(The maintainer, 2026-10-14.)* Today's
level-ups on `Pet Mart`; their statistics on the history page, from a new
repository reading the recorded `lvl` beside `TournamentShopHistoryRepo`,
which stays as it is.

**770. Graphs from 30 recorded days.** *(The maintainer, 2026-10-14.)* The
wiki has no chart extension, so a graph is bars the module draws. Tables show
from the first day; the bars from the 30th recorded day.

## Defaults (not overruled)

**771. The offer is dated by its shop day and the reading's date**: "shop day
238, read 2026-10-14". When the shop day changes is asked of the developer.

**772. The offer is kept current by hand** (`wiki-update --only` the subject),
until the app's publishing buttons cover it. Nothing is published
automatically.

**773. Statistics are counted in the bot**, per companion: days seen and the
share of recorded days (`{{Chancedisplay}}`), times discounted, the deepest
discount, last seen, and the mean and longest gap. A gap counts only where
every day inside it was recorded.
