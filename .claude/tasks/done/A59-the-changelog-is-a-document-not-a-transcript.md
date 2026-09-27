# Task A59 — The changelog is a document, not a transcript

The app's changelog pages render **terminal output pasted into a browser**. The
maintainer, 2026-08-31, pointing at the wiki's 1.19 changelog: *"I feel like all
pages can be formatted better. See how the wiki formats the diffs."*

**This is not a stylesheet job.** `Comparison.body` is a pre-rendered **string** —
34,077 characters for the data comparison on 1.20b → 1.20d — and
`templates/changelog.html` prints it. The page never sees structure, so no amount
of CSS reaches it.

**The structure is already there and unused.** Beside `body`, every `Comparison`
carries `result`, fully typed:

```
ExportDiff  -> repos: list[RepoDiff]
RepoDiff     (name, category, added, removed, changed, unchanged, only_in, rows, order)
RowChange    (key, fields: tuple[FieldChange])
FieldChange  (field, before, after)
```

On 1.20b → 1.20d that is **16 of 165 repositories** with changes. Render from
`result`; leave `body` to the CLI, which is what it was written for.

## What the wiki does that we do not

From the maintainer's screenshots of `Changelog/1.19` — treat these as the
specification, not the HTML behind them:

- **Two columns: CHANGES and NEW.** A new entry and a changed one are different
  kinds of news and do not interleave.
- **Grouped under a titled bar per type or entity** — *Card*, *Event Wish*,
  *Nametag*, *Glowfish*, *Mantaray* — each **collapsible**.
- **Tabs across the top by category**: Companion, Enemy, Event Shop, Gem Shop,
  Items, Slab Item Sort. `RepoDiff.category` already carries this.
- **One line per field, old struck through, then the new value**:
  `Drop Chance: ~~2e-07~~ => 1.5e-07`. Ours prints `before` and `after` whole.
- **Nested headings inside one entity** — Glowfish becomes *Map Data → Map*,
  *Drops*, *Details* — so a reader finds the part they care about.
- **A new entry lists its fields with no old side**: `Sell Price: => 1`.
- **Pictures and links inline** beside the name.

## The one that is not presentation

**`FieldChange` stops at the field.** For a nested field it carries the whole
structure both sides:

```
FieldChange(field='drops',
            before={... 9 drops ...},
            after={... 9 drops ...})
```

One changed drop reports the entire list as changed. The wiki drills in and
indexes each element:

```
1: ~~Glowfish Tail (0.001)~~ => Glowfish Tail (0.0002)
2: ~~Glowfish Card (0.0000003)~~ => Glowfish Card (0.0000002)
```

**Element-level diffing inside a nested field is new work**, and it is what makes
the wiki's version readable. Decide how deep it goes and where it stops — a
`drops` list keyed by index is not the same problem as an arbitrary dict, and a
diff that recurses forever will render a wall.

## Already decided

Decisions 22 and 94 stand. **Task A57 lands first and is not redone**: it fixes
what the page *says* — dead links, a name that is not a title, four pickers in
capture order, a colour key, a picture diff — and this task changes how it is
*arranged*. Take 57's corrections as the starting point.

**Do not change what any comparison computes.** This renders the same facts.

## Acceptance

- **The page renders from `result`, not `body`**, for all four comparisons.
  `body` still serves the CLI unchanged — prove it with a `changelog` run that is
  byte-identical to before.
- **Changed and new are separated**, grouped under collapsible titled bars, and
  tabbed by `RepoDiff.category`.
- **A changed field shows old and new on one line**, old struck through.
- **A nested field diffs element by element**, and the depth limit is stated with
  a reason. Paste the `Glowfish`/`drops` case, which is the worked example.
- **16 of 165 repositories on 1.20b → 1.20d**, and the same 16 after. The
  rendering changes; the facts do not.
- No page scrolls sideways, and every group is collapsible without JavaScript
  errors on a page with 165 repositories.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/app/views.py` for `ChangelogContext` and the four `Comparison` objects;
`core/diff/data.py` for `ExportDiff`, `RepoDiff`, `RowChange`, `FieldChange`;
`templates/changelog.html` for what prints `body` today;
`core/diff/changelog_render.py` for the CLI renderer that must keep working.
