# Task 36: Make every fact reader generic, and show every fact's capture

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `facts/shapes/`,
`core/extract/` (the shared helpers and the reading context), `facts/` (the
declarations), the fact view (`/facts/code`), `tests/`, `docs/adding-a-data-type.md`,
`docs/maintaining.md`

## What and why

The maintainer, 2026-10-14: push every fact reader onto the standard layout, and
make every fact show how it is captured. Measured on main the same day:

| Kind | Facts |
|---|---:|
| Shapes, spans marked | 61 |
| Runnable rules (`rule_expressions.py`), no marks: "read by hand" | 49 |
| Hand-written readers, no marks | 122 |

The 184 facts grew to 232, and most of the new ones were written by hand.

The fact history (`facts-history`, all 53 builds) shows 8 facts that ever broke
after first reading: 7 of them hand-written (`scene_spawns` 16 builds,
`crop_rules` 11, `boss_rules` 9, `anvil_recipe_unlocks` 8, and others). All
read on 1.22.

## What to build

1. **Spans for every reader, without rewriting it.**
   - A reading context is passed to every reader.
   - The shared helpers record the code node behind each value they return:
     `literal`, `text_of`, `matches`, `threshold_chain`, `branch_value`,
     `pushed_lists` and the evaluator.
   - The record keeps a mapping from each value's path to its span.
   - `/facts/code` colours a hand reader's values the way it colours a shape's
     holes.
   - **Rule facts** outline the whole function or branch they capture, labelled
     as a formula run as code.
2. **New shapes for the recurring hand patterns.** Classify the 122 hand readers
   by what they do, then add the shapes that cover the common classes. At least
   these, unless the classification shows better:
   - **Collect:** a pattern matched many times in a scope, grouped by a key hole
     (dialogue per speaker, scene spawns, counted picks);
   - **PerBranch:** a sub-shape read per branch of a dispatch, keyed by the
     branch;
   - **Join:** several shapes or rules composed into one record (`enemy_rules`,
     a rule beside a list);
   - **Run:** code executed with chosen inputs and stubbed randomness, recording
     the outputs (the rolls, generalised).

   The existing families (pushed lists, rolls, screen fills) become instances
   of these where they fit.
3. **Migrate.** Move every reader that fits onto a shape. Each migrated fact reads
   **identical values on every archived build where its old reader read**: run
   `facts-history --only <facts>` before and after. A build the old reader
   refused may be gained, as long as it reads the value later builds read.
4. **The remainder.** A reader that fits no shape stays hand-written, but uses
   the shared helpers, so it marks its spans. List each one, with why no shape
   fits, in `.claude/context/state/fact_shapes.md`.
5. **No regex over the bundle's source** (the maintainer, 2026-10-14: force tree
   parsing). Measured roughly on main, counting regex calls per reader module:
   154 facts read by the syntax tree only, 42 mix in regex, **35 use regex
   only**. The heaviest are `anvil_recipe_unlocks` (39 calls), `justice_rules`
   (30) and `boss_rules` (21), and two of those are among the facts that broke
   across builds.
   - Every reader finds its code through the syntax tree, or the canonical tree
     for shapes. Never `re` over `source`, its decoded text, or a function's
     text.
   - **Allowed:** regex on a value the tree already isolated, such as a string
     literal's contents (`"2 3 4"`).
   - **A test enforces it.** It fails when a fact module applies `re` to the
     bundle's bytes or text. Each allowed case is listed with its reason.
   - Re-measure the counts after the change.
6. **The docs say shape first.** `docs/adding-a-data-type.md` and the guide say:
   `/capture` or a shape first; a hand reader only when none fits, and it uses
   the helpers.

## Acceptance

- The kinds re-counted: shapes, rules and hand readers before and after; the hand
  count says how many remain and why.
- Every fact on `/facts/code` shows marks or an outlined rule. None shows "no
  span is marked".
- `facts-history` before and after on every migrated fact: identical, or gained
  with the later value.
- No fact reads the bundle's source with regex; the test passes, with its allow-list.
- `_customblocks.json` identical on 1.22 and 1.00.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
