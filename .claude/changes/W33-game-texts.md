---
task: W33
bump: minor
format: false
renderer: false
---
- **A quest condition carries the comparison the game checks.** `GreaterEqual`
  is written `≥` and `LesserEqual` `≤`, as the game tests `QuestStatus >= target`
  and `<= target`; any other word is reported as a problem and written as it
  stands. On 1.22 all 302 conditions are `GreaterEqual`: `Kill Pots: > 99999`
  now reads `Kill Pots: ≥ 99999`. `Module:Quest/data.json` changed 217 of 347
  rows, in `requirements` only.
- **A stamp's calculator shows the stamp's main bonus line**, the text the
  stamp window leads with and the infobox already shows (`EffectText`), in place
  of the game's shorter over-level line (`UpgradeText`). That line names a
  different stat on two stamps: Gold Ball Stamp's reads `HP Food Effect` for a
  golden ball cost reduction (`GoldBallz` is read only by the arcade upgrade
  cost), and Hermes Stamp's `STR` for an AGI bonus (`BaseAGI` is read only in
  the AGI total). Four more drop the `%` their effect is. Of 128 calculator
  lines, 89 change: 83 in wording and 6 in case only.
- The six stamps whose two texts disagree in stat or unit are a question on the
  developer list.

`format` is false: no repository or model field changed, only the text a wiki
page is built from. `renderer` is false: no logic text moved.

Tests: `tests/test_wiki_npc.py` and `tests/test_wiki_prose.py` in the worktree,
`64 passed, 2 skipped` (the two need 1.22's sections in the checkout). The
whole suite was not run. `mypy` reports two errors on these files, the same two
on `main` (`item_source_repo.py:131`, and the `spoken` call in
`tests/test_wiki_npc.py`).
