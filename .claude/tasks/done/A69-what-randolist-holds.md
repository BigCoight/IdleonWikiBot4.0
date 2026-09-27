# Task A69 — What RANDOlist holds

`RANDOlist` is 115 ragged rows and the section this project reads most often for
something other than its contents — it is where the bundle states its own version
(decision 174). **24 of the 115 have an entry, and not one of those entries says
what the row is.**

The maintainer, 2026-09-01: *"can we try figure out all the randolist entries?"*

**Everything below was measured on the 1.20d export, 2026-09-01. Re-take it.**

## The 24 names are the reader's name, not the row's

```toml
index = 0
name = "performETCaction"
evidence = "function"
```

That says *`performETCaction` reads row 0*. It does not say what row 0 is. Row 0
is:

```
mushG, frogG, beanG, poopSmall, ratB, slimeG, snakeG, carrotO, ...
```

which is the World 1 monster list, and it says so itself. Of the 24 entries,
**12 are `evidence = "function"` and 12 are `"rule"`. None is `"content"`.**

## The route exists and is barely used

`SectionIndex`'s own docstring defines `content` as *"the entry names itself, and
a `note` says how"*, and `naming/verdicts.py:147` already ranks it beside `rule`
as strong evidence. Across **every** section-index file in the project:

| evidence | entries |
| --- | ---: |
| `rule` | 92 |
| `function` | 56 |
| **`content`** | **5** |

**Five, out of 153.** The route is built, trusted and unused.

## What RANDOlist actually looks like

| | rows |
| --- | ---: |
| all words — the row spells itself out | **58** |
| all numeric | **51** |
| mixed | 6 |

**Of the 58 self-describing rows, 9 are named.** Forty-nine rows are sitting
there saying what they are and carrying no name. A sample of the unnamed:

```
[ 4] STR, AGI, WIS, LUK, UQ1val, UQ2val, Defence, Weapon_Power
[ 7] Cardboard_Boxes, Silkskin_Boxes, Wooden_Crates, Natural_Crates, Steel_...
[10] Goblin_Gorefest, Wakawaka_War, Acorn_Assault, Frosty_Firefight, ...
```

## What to build

**Phase 1 — name what the rows say about themselves.** The 58, by content, with
a `note` saying how the name was reached. This is where the return is.

**Phase 2 — the 51 numeric rows, honestly.** They cannot name themselves.
Whatever reads them is the only evidence, and *"read by `performETCaction`"* is a
weak claim that the existing 12 entries already make. **Decision 22 governs: a
row nothing can name stays unnamed and goes to
`reports/questions-for-the-developer.md` with its contents.** Do not promote a
reader's name into a row's name to clear a count.

**Phase 3 — the route, not just this section.** `content` being used 5 times in
153 is the general finding. Say whether the other ragged sections have the same
shape, with a number; if they do, that is a residue brief and not this task.

## The distinction that has to survive

**A reader's name and a row's name answer different questions and both are
worth having.** *"`WorkbenchStuff` reads row 13"* is true and useful. It is not
*"row 13 is the cog build requirements"*. **Do not delete the 24 existing
entries** — establish whether the schema can carry both, and if it cannot, say
which wins and why before changing any of them.

## Already decided

Decisions 22, 24 and 174 stand. `RANDOlist` is where `stated_version.py` finds
the version banner by **pattern, never by index** — *"it moves whenever the
developer adds a row"* — so **nothing here may make anything depend on a row
number**, and a name is not a licence to index by position.

## Acceptance

- **All 115 rows have a verdict**: named from content, named from a reader,
  or unreachable and in the developer list with its contents shown.
- **The 58 self-describing rows are named from their contents**, each with a
  `note` saying how, or the ones that resist are listed with what defeated them.
- **The 24 existing entries are accounted for** — kept, superseded, or both —
  with the rule stated once rather than case by case.
- **Nothing is named after its reader to clear a count.** Paste how many rows
  ended unnamed; a large number honestly reported is a pass.
- **`content` usage across all section indexes, before and after.**
- `stated_version.py` still finds the version by pattern, and a test proves no
  new code reads `RANDOlist` by index.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`overrides/names/section_indexes/README.md` for what evidence an entry needs and
what `rule`, `function` and `content` mean; `core/naming/verdicts.py:147` for how
they are ranked; `core/store/stated_version.py` for the one thing that reads this
section today and why it never indexes; `generated/sections/<v>/RANDOlist.json`
for the rows themselves.
