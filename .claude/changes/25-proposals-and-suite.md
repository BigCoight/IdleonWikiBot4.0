---
task: 25
bump: minor        # minor = new capability, patch = fix or refactor
format: false      # true if the shape of the exported data changed
---
- `logic --with-proposals` shows a save-slot name nobody has confirmed yet,
  marked `save.OptionsListAccount[71 ?Dungeon XP]` rather than the confirmed
  shape's `[71 = Dungeon XP]`. Off by default; verified byte-identical against
  the installed build with the flag absent. Refused together with `--markdown`,
  so a proposal can never reach `_rules.json` or the archived pages.
- A run with the flag on reports how many save-slot names it showed and how
  many of those were proposed rather than confirmed.
- The test suite parsed the same 24 MB game bundle five times over, in three
  files. One session-scoped fixture (`tests/conftest.py:real_decipherer`)
  makes that one parse: the full suite went from 63.4s to 28.9-29.3s, measured
  across repeated runs.
- The five real-bundle tests are marked `@pytest.mark.slow` (registered in
  `pytest.ini`); `pytest -q -m "not slow"` runs the other 1,594 in ~18.5s. The
  full run (step 6, and CI) still runs everything -- the marker only changes
  what an opt-in filter chooses to run.
