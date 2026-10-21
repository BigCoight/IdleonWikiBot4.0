# The changelog as one page per build

Decisions for `Changelog/<build>`: one module call (`{{#invoke:Changelog|build|<build>}}`) drawing `Module:Changelog/<build>/data.json`, nested area → system → Changed / New → row → field → sub-field. Measured on 1.22 → 1.23 (2026-10-21).

## 1. Every repository is marked gameplay or plumbing, in one file

`overrides/layout/changelog_systems.toml` lists every registered repository under `gameplay` or `plumbing`. Code facts (`*Facts`), server repositories (`repos/server/`) and `*History` repositories are never published and need no entry; the repositories in `changelog_pages.toml`'s `excluded` stay excluded. A test fails when a repository is in neither list, in both, or in a list and excluded.

- The first lists are proposed by rule (fill, order, place, layout, glyph, scene, exit, readout and pool tables are plumbing) and reviewed by the maintainer.
- **Why a list and not a default**: a repository a new build adds publishes only after someone decides it should. **Why not a class attribute**: it would touch 310 files of the repository layer for a publishing decision.
- Measured: 491 repositories; 130 code facts, 13 server, 4 history, 34 excluded, 310 marked.

## 2. Every change is listed

No row cap and no "…and N more" (the maintainer: "Every change must be listed"). Each system starts folded, so a long one (Breeding Infinite Territory, 50 rows on 1.23) costs a reader nothing until opened.

## 3. Areas come from the registry category

`Worlds/N` → `World N`; `Item` and `Item/Sources` → `Items`; `Enemies`, `Cards`, `Arcade`, `Talents` keep their names; a `Misc/<X>` subfolder is its own area (`Equinox`, `Weekly Boss`); plain `Misc` → `General`. The renames sit in `changelog_systems.toml`.

## 4. Which problems hold a repository back

A repository is left off the page, and listed on the update-day checklist as a break, when on either build it:

- builds no rows,
- reads a code fact the build lacks (`… is not in _customblocks`), or
- runs a rule reading a value nothing binds (`… is not bound`).

Data warnings (a duplicate key, a repeated name, a requirement on no portal) stay on the checklist and do not hold the repository. On 1.23: 11 of the 36 repositories that logged anything.

## 5. Readable rows

The wiki's names come from a readability section per repository in `changelog_systems.toml`: a field renamed, two fields merged into one (a bonus and its quantity; a cost's mantissa and exponent), the field that names a row whose key is an index, fields hidden. A field holding a structure is written as its parts, never as JSON. Numbers go through `numbers.wrapped` (the field's template from `overrides/wiki/number_templates.toml`), and things are drawn through the wiki's display templates, as on the per-repository pages.

## 6. A rule reading an unbound save value

Using a new account's value for an unbound read belongs in `core/logic/run_rule.py`, the Master Architect's. The change is written up for the architect (`.claude/context/for-the-architect-new-account-bindings.md`); this task lists the unbound reads on the checklist.

## 7. Scope

- The per-repository pages for 1.20 to 1.22 stay as they are.
- "History on each page" (in the task's title, not in its brief) is not part of this task.
- `Changelog/2026`'s version list gaining 1.23 is a one-off article edit, asked for separately.
