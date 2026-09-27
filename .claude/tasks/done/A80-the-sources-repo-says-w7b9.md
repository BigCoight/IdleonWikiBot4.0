# Task A80 — The sources repo says w7b9

The maintainer, 2026-09-04: *"i also need a cleanup on sources repo"*.

`SourceRepo` answers *where does this item come from*, which is one of the
questions a wiki reader actually arrives with. Today it answers it in the game's
internal vocabulary, repeats itself, and in 467 places quotes the engine.

**Everything below was measured on the 1.20d export, 2026-09-04. Re-take it.**

## What it holds

1,971 items, 6,775 sources.

| origin | sources | | origin | sources |
| --- | ---: | --- | --- | ---: |
| `DropTableRepo` | 3,333 | | `RecipeRepo` | 412 |
| `EnemyTableRepo` | 1,043 | | `custom_sources.toml` | 305 |
| `NpcRepo` | 596 | | `VendorRepo` | 149 |
| `CodeGrantRepo` | 571 | | `GemShopRepo` | 125 |

## Three faults, measured

**1. It mostly does not know the name of anything.**

| field | empty | |
| --- | ---: | --- |
| `name` | 5,749 / 6,775 | **84%** |
| `page` | 6,500 / 6,775 | **95%** |
| `reference` | 0 | — |

`Source.render` falls back to `reference`, so a reader is told the source of
Aegean Coral is **`Drop: w7b9`**, and of a Falloween Nametag **`Drop: cropfallEvent1`**.
The model permits both to be empty — `name` is *"where one is worth showing"* —
so **the first question is which of those 5,749 are legitimately nameless and
which are simply unresolved.** Those are different answers and the ratio is the
finding. A monster id, a map id and a shop index each have a table that spells
them out; `AssetRepo`'s `NamedBy` is this project's existing worked example of
recording *how* a name was arrived at rather than only the name.

**2. It repeats itself.** 481 sources (7%) are **byte-identical duplicates**
within one item's own list, across 124 items — `Trophy2` and `SilverPen` carry 30
each of 254. A further **963** repeat the same `(kind, reference)` pair while
differing in `chance` or `quantity`; some of those are real (a monster dropping
one item at two rates) and some are the same fact read twice by two origins.
**Separate them before deleting anything** — decision 24, a count is not a cause.

**3. 467 `Code` sources quote the engine.** `scripts.ActorEvents_1._event_KILL`,
`scripts.ActorEvents_670._customEvent_OwlStuffz`. Every one is a decision 22
case: **a symbol is not a name, and an admitted gap beats an invented one.** A
`Code` source that cannot say more than the handler it came from should say so
in a way a reader understands, or not claim to be a source.

## Why this and the changelog are separate tasks

Task A79 makes the changelog stop printing fields a reader has no use for. **It is
forbidden from hiding `reference`**, because that would bury fault 3 rather than
fix it. This task fixes it where it is wrong. If this lands first, 79 has less to
do — and that is the right order, not a dependency.

**This task changes the export**; 79 explicitly must not.

## Acceptance

- **The 5,749 nameless sources split into resolvable and legitimately nameless**,
  with the count on each side and the route named for each resolvable group.
  Resolve what you can and **leave the rest admitted** rather than filled in.
- **`page` likewise** — 95% is either a missing derivation or a field that has no
  business being on every source. Say which.
- **The 481 identical duplicates are gone**, and you say what produced them.
- **The 963 same-`(kind, reference)` pairs are classified** before any are
  touched: which are two real rates and which are one fact counted twice.
- **No exported source carries a `scripts.` reference**, or if some must, they
  are counted and the reason is written down.
- **A test per route** that a source keeps naming its `origin` — a wrong source
  has to stay traceable to what wrote it.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`models/item/source.py` is the model and its docstrings say what each field is
for; `repos/item/source_repo.py` assembles them; `overrides/tables/custom_sources.toml`
is the 305 written by hand. `models/enums/asset_kind.py`'s `NamedBy` is the
pattern for recording how a name was arrived at. `reports/repo-overlap.md` is
Task A68's sweep of which repository carries which field.
