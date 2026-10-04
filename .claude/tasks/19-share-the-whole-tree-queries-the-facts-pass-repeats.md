# Task 19: Share the whole-tree queries the facts pass repeats

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S

**Touches:** `core/extract/*.py` readers whose `Fact.block` is `None`,
`core/extract/facts.py`

93 of the 126 facts have `block=None` and take 278 s of the 279 s the pass
spends reading facts on 1.22 (`.claude/context/state/facts-pass-timing.md`).
Each starts from the whole tree: the top six spend 10-12 s in tree-sitter
queries (one whole-tree query is 2.2 s; `frog_cauldron` runs 31, `forge_card_drop`
9, `obol_rules` 5), and `companion_legacy_odds` walks it in Python (8.1 s a walk).

Share the whole-tree captures through `remembered` (`facts.py`): readers that
ask for the same shape (a call by property name, an assignment to a property)
take one result from a pass-wide memory instead of each re-running the query.
The saving is unmeasured; the ceiling is the 278 s, and with one query per
distinct pattern at 2.2 s it is well over the 60 s bar.

Acceptance: `_customblocks.json` byte-identical on 1.22 and 1.00; the pass time
before and after.
