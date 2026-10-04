# Task 17: Make the facts pass fast again

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S · **Touches:**
`core/extract/code_literals.py`, `core/extract/dialogue.py`, `core/extract/facts.py`,
`tests/`

## What and why

`extract --version 1.22 --facts-only` took about 130 s last week. It now takes
**746 s**, measured 2026-10-04. Every merge that touches extraction pays that
cost, and so does every worker that re-extracts.

Measured on 1.22 (`49a106e5ea60`), timing each of the 126 facts in
`FACTS` one at a time after a single parse (5.0 s) and `find_definitions` (3.1 s):

| Fact | Seconds | Note |
|---|---:|---|
| `dialogue` | **423** | 57% of the pass |
| `frog_cauldron` | 16.1 | |
| `companion_legacy_odds` | 15.3 | |
| `obol_rules` | 14.4 | |
| `killroy_shop` | 13.4 | |
| `forge_card_drop` | 13.2 | |
| the next nine | 8–11 each | |
| all 126 | 746 | all of the top 15 have `block=None`: each scans the whole tree |

**Why `dialogue` is slow (cProfile, 537 s under the profiler):**
- `place_of` is called **54,957 times**, once for each of the 27,299
  `this._<list>.push(…)` calls, twice over: once by `_line_lists` and once by
  `_listed`.
- In 210 of those calls, `place_of` reaches `_named_before`. That runs a
  tree-sitter query over the whole enclosing `sequence_expression`, taking
  **0.9 s each, 507 s in all**.
- The sequences are the bundle's few huge statement chains, so the same
  sequence is queried again and again for the same `__name__` assignments.
- The cause was added by `d6731efd` (W16, 2026-10-01), which made the reader
  find every list an actor fills.

## What to build

1. **`_named_before` queries each sequence once.**
   - Cache the sequence's `__name__` assignments (start byte, variable,
     behaviour) by the sequence node.
   - Answer each call with a bisect on the assignment's start byte.
   - The cache lives for one facts pass, never across builds.
2. **`dialogue` resolves each push's place once**, not twice. Compute it in
   `_pushes`, or share it between `_line_lists` and `_listed`.
3. **The output is byte-identical.** Compare `_customblocks.json` for 1.22
   before and after, and for one early build (`1.00`), which goes through
   `normalise`.
4. **Measure the rest and report it; do not fix it.**
   - Time the pass again after the fix.
   - Report the 15 slowest facts left, with what each one scans.
   - If the readers with `block=None` share one cause (each queries the whole
     tree), say how much one shared pass would save. Write a residue brief if
     the saving is over 60 s.
5. **The extract report shows time per fact.**
   - `extract --facts-only` prints the slowest five, so the next regression is
     visible at the merge.
   - Add a field to the result, not a new file.

## Acceptance

- `extract --version 1.22 --facts-only` time is reported before and after;
  `dialogue` under 30 s.
- `_customblocks.json` identical on 1.22 and 1.00.
- A test on a small bundle fixture: two behaviours in one sequence, so that
  `place_of` names both correctly from the cache.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
