# Task A73 — How do I improve this

Every repository answers *what does this thing do*. Nothing answers **what
improves this stat**, which is the question a player actually has. The wiki has
tabs for it — *Pet Damage*, *Shiny Chance/Speed* — listing every bubble, meal,
star sign, talent and card that touches one number, across systems that share
nothing else.

The maintainer, 2026-09-02, pointing at those tabs: *"is it possible to make our
own version of it?"* **Yes, and closer than it looks.**

**Everything below was measured on the 1.20d export, 2026-09-02. Re-take it.**

## The material is already exported

| | |
| --- | ---: |
| repositories carrying a bonus or description field | **88 of 168** |
| rows across them | 7,686 |
| non-empty text rows | 6,519 |
| **templated bonus strings** (containing the game's `{` placeholder) | **~2,600** |

A probe for `Shiny` finds **40 rows across 20 repositories** — cards, bubbles,
achievements, artifacts, feathers — which is the shape the wiki's tab has.

## The game carries its own vocabulary, and it is partial

`MealRepo`'s Croissant:

```json
{"name": "Croissant", "bonusText": "+{% Mob Fighting Damage", "bonusKey": "PetDmg",
 "description": "Carl loves these!"}
```

**`bonusKey` is the game's own machine name for the effect** — `PetDmg`, and the
wiki's tab is called *Pet Damage*. There are **260 distinct values**: `TotDmg`,
`Mcook`, `Npet`, `VIP`, `Lexp`, `KitchC` and the rest.

**It exists on two repositories.** `MealRepo` and `BubbleRepo`, and nowhere else.
So the game hands over a vocabulary and applies it to a fraction of what uses it.

## Two traps, and both are in that one record

**1. The game says `Mob`; the wiki says `Pet`.** The bonus text is
`+{% Mob Fighting Damage` and the key is `PetDmg`. A text search for "Pet Damage"
across the whole export returns **zero rows** while the wiki lists five.
**A tab label is a human act of grouping**, and the words a player searches for
are not the words the game wrote.

**2. A meal's `description` is a joke.** *"Carl loves these!"* is flavour; the
effect is in `bonusText`. Templated bonus strings are spread across at least
eight field names:

```
description 1000 · bonus 896 · effect 345 · rewards 117
bonusText 74 · lvlUpText 71 · desc 71 · requirement 69
```

**38 repositories have a `description` and no bonus or effect field at all**, so
reading the obvious field gives you flavour text and calls it an upgrade.

## What to build

**Phase 1 — find the effect, per repository.** Which field holds the bonus, for
each of the 88. A table. `description` is right for some and flavour for others,
and only reading them says which.

**Phase 2 — a bonus vocabulary, starting from the game's own.** The 260
`bonusKey` values are the seed and they are evidence. Extending them to the other
86 repositories is inference, and it is proposed rather than confirmed —
**decision 22 governs, and this is the naming pipeline's shape, not a new one.**

**Phase 3 — the index, and a page per bonus.** Every row that grants a bonus,
with its name, the repository it came from, and its own words. The wiki's columns
are *Name · Category · Description*, and `Category` is the repository.

**Phase 4 — what nothing classifies is reported, not hidden.** A bonus string
nobody can file is a finding. Publish the count.

## Already decided

Decisions 22, 24 and 94 stand. **A grouping nobody can evidence is a proposal**,
carrying its confidence and its route like every other name in this project. Do
not invent a tab because it would look complete.

**This is not Task A71.** That one asks where an item *comes from*; this asks what
a bonus is *granted by*. They share no field and should share no code, but they
will both want to be right about `SpecificItemRepo` — check before assuming.

## Acceptance

- **All 88 repositories have their bonus field identified**, with the 38
  description-only ones resolved either way.
- **The 260 `bonusKey` values are carried as evidence**, and anything beyond them
  is `proposed` with its route.
- **The wiki's own tabs are the test.** Reproduce *Pet Damage* and
  *Shiny Chance/Speed*, and say for each entry the wiki lists whether we found
  it, and for each we found whether the wiki has it. **Both directions.**
- **`Mob` and `Pet` are reconciled** — the search finds the thing under the word
  a player would use, and the record still says what the game said.
- **Bonus strings nothing classifies: a count and a sample.**
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`repos/world4/meal_repo.py` and `repos/world2/bubble_repo.py` for the two that
carry `bonusKey`; `core/naming/` for how a proposal carries its confidence and
route, which this reuses rather than reinvents; `core/wiki/` for how a generated
page is written, if the answer is a page.
