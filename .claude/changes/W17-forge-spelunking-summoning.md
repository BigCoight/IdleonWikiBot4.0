---
task: W17
bump: minor
format: true
renderer: false
---
- **Two new code facts**:
  - `forge_card_drop`: the roll made when bars leave a forge slot. It holds the
    roll's size per slot (`ForgeEtcDetails("CardChance")`: 100, 400, 100000),
    the card per slot (`CardsC16` below slot 4, `CardsD16` after), the
    more-than-3-bars bound, the 0.6 power, the Puff Puff Go bonus (2 a level,
    rounded up) and the cap list `RANDOlist[42]`.
  - `spelunking_auto_mode`: when the Auto button is offered (`CanWeUseAUTO`),
    the counter it acts on (`1 + t + floor(t/4)` per 10 ms update, below -35;
    -15 after an elixir, 130 after the hole), the 25-spot search, the tool
    lists, and each elixir's rule with what raises its flag.
  - Both read the same from builds 1.21 and 1.22.
  - `threshold_chain` now reads a step of two `||` comparisons as below the
    larger.
  - Small syntax shapes the facts share are in `core/extract/code_shapes.py`.
- **Two new repositories**:
  - `ForgeCardDropRepo` (Worlds/1): one row, `forge`, with a tab per four
    slots.
  - `SpelunkingAutoModeRepo` (Worlds/7): one row, `auto`, with elixirs
    numbered from 1, the shop upgrade and the gem purchase resolved, and the
    gem purchase's maximum as the top tier.
- **Wiki data pages**:
  - `Module:Forging/data.json` (new subject `forging`): tabs, multipliers,
    bars for a certain drop, and chances per collection.
  - `Module:Spelunking/data.json` gains `auto`: five speeds and a rule per
    elixir.
- **Suite**: run in the worktree with 1.22's sections copied into its
  `generated/` and `extract --facts-only` rerun there. 4486 passed, 129
  skipped (no archive corpus in a worktree), 1 failed.
  - The failure, `test_wiki_titles` on `Template:CompanionTable/price`, also
    fails on `main`.
  - `ruff` is clean.
  - `mypy` reports 80 errors in 7 files that this branch does not touch; the
    same 80 are reported on `main`.
