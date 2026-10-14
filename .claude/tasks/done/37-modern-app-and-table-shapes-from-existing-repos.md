# Task 37: A modern app, and a labeller that knows the table shapes we already parse

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `core/app/`
(every template and view), `core/tools/labelling/`, `core/tools/` (the repository
writer), `tests/`, `docs/maintaining.md` (screenshots)

## What and why

The maintainer, 2026-10-14, on the labelling screen: you should not have to
scroll sideways to read the game text. He approved a mockup, "so much better",
and asked for every page in that style, much more modern and user-friendly.

The mockup's design:
- the table's **detected shape** in a left panel (groups, rows per group,
  columns, and the keys);
- **compact column cards** in a responsive grid, each with name, type, a
  suggestion badge, a few wrapped sample values with "more", and "not exported";
- a **preview** of the repository's rows, as a fixed-width table with
  truncated cells;
- **no "Evidence" field**, which the maintainer doesn't need.

He also wants **a list of common settings for repositories**, mined from the
ones we already parse: nested lists of any depth, and what each level means.
Today the labeller understands only flat rows. `HintDesc` (in-game hints) is a
list of worlds, each a list of `[title, text]` rows, and the screen shows each
world as one long line.

## What to build

1. **Mine the shapes we already parse.** Read every table-backed repository's
   `build()` and section, and classify the patterns. For example:
   - flat rows, keyed by position or by a column;
   - n-level nesting, keyed per level (`world:position`);
   - parallel columns zipped;
   - packed strings split on a separator;
   - a section cut into fixed-size groups;
   - rows of a fixed width with a trailing variable part;
   - a dict keyed by id.

   Count each pattern, name the repositories behind it, and write the catalogue
   to `.claude/context/state/table_shapes.md`.
2. **Presets in the labeller.** The labeller detects a section's shape: its
   **dimensions** and the size range at each level. It offers the matching
   presets from the catalogue, and lets you name what each level means
   (`world`, `position`) and how rows are keyed. Nested sections of any depth
   label, preview and save. `HintDesc` saves as one row per hint, keyed
   `world:position`. The repository writer generates the `build()` for each
   preset.
3. **The labeller redesigned to the mockup.** Shape panel, column cards with
   wrapped samples and "more", the preview with truncated cells, no sideways
   page scroll. Drop the Evidence field, along with its plumbing if nothing
   else reads it.
4. **Every page in the same style.** One design system: spacing, cards,
   badges, buttons, tables with truncation and expand, empty states, the
   progress bar, and readable on a phone. Go page by page: update, report, not
   yet read, data, label, capture, facts and fact in code, find, catalogue,
   changelog, rules, handlers, commands, commit. Python and hand-written
   JavaScript only, as now.
5. **Capture knows the structured shapes** (the maintainer, 2026-10-14). He
   clicked `"Grasslands2"` inside the `Costs2TypeAnvilPA` threshold chain and
   got one string piece, with "click the next piece". Capturing the chain meant
   clicking every step by hand, though the Chain shape reads it whole. Today a
   click takes the innermost expression, and the chain is offered only when the
   whole ternary happens to be selected.
   - **Look outward from the click.** On any click, test the enclosing
     structures too: a threshold chain, an equality (keyed) chain, screen
     fills, a dispatch branch, a pushed list. Offer the largest one that fits
     first, as one action, with its preview ("Threshold chain: 26 steps,
     `AnvilPAstats[2]` to item").
   - **The anchor is filled in**: inside a dispatch branch, the fact anchors
     on `Branch(block, key)` automatically.
   - **Captured code is tinted.** Code an existing fact reads is marked, and a
     click there says "already captured by `anvil_point_costs`", linking to
     `/facts/code`. Uncaptured literals stay plain, so what's left shows at a
     glance.
   - **Pieces stay as the fallback**, for code no structure fits.
   - **The searched string is highlighted** wherever it occurs in the drawn
     code, and the view opens scrolled to its first occurrence. Today the
     maintainer's highlight came from the browser's own Ctrl+F.
   - **Fix what the screenshot of 2026-10-14 shows:**
     - with 3 pieces selected, the holes table lists only one (the anchor
       string) and "Preview with these holes" reads `{}`;
     - the holes table scrolls sideways inside the panel;
     - the function list names two different functions `make`. Name each one
       by its behaviour and event, as `/handlers` does.
6. **Screenshots in `docs/maintaining.md` retaken.**

## Acceptance

- The catalogue lists every pattern with counts and repositories. Every
  table-backed repository falls into one pattern or is listed as custom.
- `HintDesc` labels and saves as a nested repository with world and position
  keys; one other nested section of depth 3 or more does too, if any exists.
- No page scrolls sideways at 1280 px or 390 px wide. The crawler test still
  passes. A screenshot of each page is in the report.
- On 1.22, one click on any string in the `Costs2TypeAnvilPA` chain offers the whole
  chain first, anchored on its branch, and says it is already captured by
  `anvil_point_costs`.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
