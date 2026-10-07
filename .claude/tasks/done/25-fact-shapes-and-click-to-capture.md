# Task 25: Fact shapes, and capturing a fact by clicking the rendered logic

**Model:** Opus · **Effort:** `high` · **Size:** L · **Depends on:** Task 21;
Task 22's "Not yet read: code" links into it · **Touches:** `core/logic/` (code
positions through the renderer, a canonical tree), `facts/` (the shape library),
`core/app/` (the capture view), `tests/`

Part 5 of the maintainability series (21–25), scoped by the maintainer on
2026-10-06.

## What and why

Today a new fact for a new system means walking the tree-sitter syntax tree, or
a regex over minified code, by hand. `tiny_cog_roll`'s regex is pinned to
minified aliases (`c.`, `m.`, `q.`, `h.`, `a.engine`). It breaks on any rename,
added term or reordering, and it breaks as a whole with no hint of what moved.

The maintainer wants a fact captured by clicking the rendered game logic and
labelling it. The design discussed and accepted on 2026-10-06 has three parts.

## What to build

1. **Measure first.** Run today's 133 readers over all 53 archived captures.
   - Count how often each one refused, and between which builds. That is the
     fragility baseline.
   - Classify the readers by shape: threshold chain, literal, list, dispatch
     branch, pushed list, save slot, runnable rule, or custom.
   - Report how many fit a shape. That number is how much of the work the screen
     will cover.
2. **A canonical tree, separate from the pretty-printer.**
   - Minified aliases resolved; comparisons put in one direction (`P<5` → `5>P`);
     the operands of `+` and `*` sorted; parentheses and temporaries removed.
   - Templates match this tree. Improving the renderer's text must never break a
     template: Task 11 moved the text of 165 rules.
   - **Every node keeps its original code position**, so a click on the render
     finds the node.
3. **The shape library.** Each shape is a typed declaration for Task 21's
   builder.
   - Shapes are **anchored on what the minifier never renames**: string literals,
     `_customBlock_` names, behaviour names, save keys.
   - A shape **captures small pieces near its anchor**, with `...` for anything
     and named, typed holes. One changed term costs one hole, not the whole fact.
   - Every hole is **range-checked** (a chance in (0, 1), a tier from 1 to 20)
     and must match **exactly once**. Zero or two matches is a refusal naming the
     hole.
   - **Where the code is a function, run it instead of matching it**: a
     threshold chain is read by running the expression through the rule runner
     over its input range. Any rewrite that keeps the behaviour keeps the fact.
   - **A custom reader stays possible**, in the same declaration type.
4. **Robustness across builds.**
   - Each declaration runs on every archived capture and keeps a value-per-build
     history.
   - A changed value is flagged for review.
   - A failed match shows the **nearest candidate** and the difference.
5. **The capture view** in the app's `/rules` and `/handlers` pages:
   - select an expression, and the app offers the shapes that fit, each with a
     preview of the values it would read on the newest build;
   - name the holes: names are suggested from nearby strings (`"Grid_Bonus"` →
     `grid_bonus`), and types from the values;
   - preview the facts' export;
   - save, which writes the declaration and a test made from the captured values.
6. **`companion_legacy_odds` stops walking the bundle in Python**, Task 21's
   residue. It is the slowest fact: 17.4 s of the 262 s pass on 1.22, from four
   `walk(body)` calls over 10.7 M nodes. Read what it needs as shared queries.
   The record must be equal as parsed on 1.22 and 1.00, timed before and after.
7. **Migrate the readers that fit a shape**, the custom ones excepted. Each
   migrated fact must give byte-identical output on every archived build where
   the old reader worked.

## Acceptance

- The fragility baseline and the shape count reported.
- `tiny_cog_roll` and the Birthday-style threshold chain captured in the view,
  from a click to a saved declaration, with identical values on 1.22.
- One fact rewritten into a deliberately renamed and reordered build still reads,
  and one with a hole deliberately removed refuses, naming the hole and showing
  the nearest candidate.
- `_customblocks.json` is identical on 1.22 and 1.00 after the migration.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
