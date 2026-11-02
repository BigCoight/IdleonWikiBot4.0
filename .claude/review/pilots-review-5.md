# The three pilots, fifth review (W115b)

Branch `task-W115b` at `82afa5bc7` (after 2a: one `Rule`, `Percent.to_factor`, the hook under 30 s). Lists compared with the merge base `b9ec0d271`, moved and flattened files matched to their old paths. Sizes from the worker's show (`show.md`, 2026-11-03).

## Verdict

| Pilot | Subject | subject+repos+models: main → branch | Lists | Verdict |
| --- | --- | --- | --- | --- |
| Arcade | `world_2/arcade.py`, 50 lines | 1,285 → 1,119 (−13%) | off every list | accepted |
| Caverns | `world_5/caverns.py`, 91 lines | 4,356 → 3,865 (−11%) | off every list | accepted |
| Bonuses | `all_systems/bonuses.py`, 31 lines | 1,311 → 1,391 (+6%); with views and `core/bonuses`, 4,020 → 5,195 (+29%) | subject off; see below | not yet |

## Bonuses: fixed since review 4

- `core/wiki/bonus_grants.py` is gone; `grant_entries` with it. The shared shown pieces live in `subjects/_core/bonus_shown.py` (66 lines), which answers review 4's ruling question by placing them subject-side.
- The stat index (`StatBonusRepo`) is off the lists.

## Bonuses: left (each a refusal at merge)

1. **`core/bonuses/row_reads.py` is a new file carrying listed cases**: Any 32 (misc 25, explicit 7), pyright 4, banned `Any` 8 and `spaced` 1. They moved out of `terms.py` and `formulas.py`, which is how those two left the Any list. A new file holds none, and a case moved to another file is not a fall. Its docstring calls it a holding place "until the models take over": that take-over is the work left, or a ruling that this file is the place and its rows typed.
2. **`group_label` still cuts the amount off the game's text with a regex**: `LEADING_AMOUNT` moved to `core/wiki/readouts.py`; review 4's item 2 is unchanged.
3. **Knock-on Any rises not cleared**: `world_3/atom_collider.py` misc 38 → 41, `world_6/compass/windwalker.py` misc 125 → 126 (files unchanged; the declaration changes reach them). Same as review 4.
4. **`ratchets.toml` `pending_constants` 57 → 59**: same as review 4.
5. **Size**: the Bonuses pilot is the one pilot that grew. Views (770 lines, 6 files) and `core/bonuses` (+325, 5 more files) carry what the subject shed. A pilot is meant to show the shape that makes the code smaller; the show should say which of the 1,175 added lines replace code elsewhere (the item misc reading, the old totals) and which are new reach (worn items, gates, curves, Equinox Fill Rate).

## Lists overall (branch against the merge base, moves matched)

| List | Base | Branch |
| --- | --- | --- |
| Any rows | 31,266 | 29,958 |
| pyright | 4,404 | 4,257 |
| shortcuts | 4,619 | 4,323 |
| subject shapes | 1,086 | 1,004 |
| banned patterns | 3,560 | 3,313 |

Every other per-file rise is a moved file (`card_pack.py`, `boss.py`, `jelly_operator.py`, `multi_meritocracy.py`, `pet_mart.py`, …) carrying its old folder's counts unchanged. `one_module_folders` is a new ratchet at 154.

## Before the merge

- The stale `_customblocks` records: regenerate `stat_formulas`, `arcade_bonus_rule`, `arcade_cost_rule`, `rule_calls` on main's newest (`extract --version 1.25 --facts-only --only <one>`, one fact per run), or Arcade builds 0 rows and 8 bonus sources drop.
- The page proofs (Arcade, Caverns, Bonuses, Upgrade Vault, Divinity, Construction) are the worker's, from scratch tools; the sandbox pass rechecks them.
