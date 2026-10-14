---
task: 35
bump: minor
format: false
renderer: false
---
- **`server record`** also reads the top three of the three tournament divisions
  (`_T_LEAD/T0..T2`) and three raid tiers (`_RD_LEAD/R0..R2`) while their
  registration is open, and appends a line to
  `archive-server/leaderboard-history.jsonl` when a board's top three changed.
  Pets are stored as numbers from `archive-server/leaderboard-pets.json`.
- **`LeaderboardHistoryRepo`**: one row per board per day per place (name, score,
  pets); the last line of a day is its standing. It appears in an export once the
  history file exists, so exported data is unchanged until then.
- The workflow commits both new files.
