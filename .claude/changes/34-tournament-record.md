---
task: 34
bump: minor
format: true
renderer: false
---
- **`server record`** signs in and appends the tournament shop's day to
  `archive-server/tournament-history.jsonl`: shop day, time read, the document's
  `updateTime`, the shop and level-up rows as `[CompanionDB index, base, price]`.
  A day already recorded adds nothing; a missed day is absent. About 200 bytes a
  day for 5 shop and 5 level-up rows.
- **`.github/workflows/tournament-record.yml`** runs it every six hours and by
  hand, never on a pull request, with `contents: write` only and the token from
  the `IDLEON_REFRESH_TOKEN` secret, written outside the checkout and removed
  after the run.
- **`TournamentShopHistoryRepo`**: one row per recorded day per companion, keyed
  `day:companionId`, with price, base price, discounted, shop day and times. It
  appears in an export once the history file holds a day.
