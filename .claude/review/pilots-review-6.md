# The three pilots, sixth review (W115b)

Branch `task-W115b` at `c5e0c84bd`, answering review 5. Lists compared with the merge base `b9ec0d271`, moved and flattened files matched to their old paths.

## Verdict: all three pilots accepted

| Review 5 item | Now |
| --- | --- |
| `row_reads.py` holding moved cases | on no list; typed (`JsonLike`, `spaced`) |
| `LEADING_AMOUNT` regex on game text | gone; a group's label is the game's words for its term's key (the via table), else the system |
| `atom_collider` / `windwalker` Any rises | base list was stale: atom_collider lowered to 37; windwalker reads 126 on base and branch (its row stays one above the base file) |
| `pending_constants` 57 → 59 | 57: the jar and harp caps read from `CanWeAfford_Jar`/`_Harp` through `SteppedRepo.bought_while` |
| Bonuses size | split in the handoff: of about +1,240 net, +405 game reads replacing hand-kept data (toml −633), +210 new reach, +625 restructure replacing about 900 lines of subject helpers |

Lists, branch against base: Any 31,266 → 29,868, pyright 4,404 → 4,253, shortcuts 4,619 → 4,323, shapes 1,086 → 1,004, banned 3,560 → 3,304. No per-file rise but windwalker's (above) and the three shortcut kinds the branch added (`unit scaling`, `copied fields`, `fact lookup`), allowed at review 4.

## For the maintainer

- **Duplicate group labels on the Bonuses page**: under the ruling in item 2, 8 stats show two groups with the same label (AGI: two "Stamps", two "Star Signs"), their keys being code names with no game words. A reader sees two groups that look alike; the ruling may want a tie-break (the way a shared bonus name takes the type, then the system's words, then a number).
- `test_move_places` fails on main as well (measured), not from this branch.

## Before the merge

Regenerate on main's newest, in order: `stat_formulas`, `arcade_bonus_rule`, `arcade_cost_rule`, `buff_cavern_rules`, then `rule_calls` last (`extract --version 1.25 --facts-only --only <one>`).
