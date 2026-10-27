# Every fact declarative, through one shapes library

Rulings made by the maintainer on 2026-10-27, before any code was written.

## The picks stay text in this task

`weekly_shop_picks` keeps each pick as the push's code, written as the bundle
writes it. `repos/world_2/weekly_battles/weekly_shop_pick_facts.py` runs it with
`run_rule`. Turning the picks into rule records changes that repository and the
fact's output. That work belongs with the repositories, not here: here, output
stays identical.

## The library pieces

- `Screen(holds)` (`facts/shapes/anchors.py`): every behaviour whose prototype
  holds each anchor, each read as one whole scope. The pieces decide which one
  it is. This replaces `behaviour_prototype(..., "scripts.ActorEvents_N")`, the
  hand-written `_screen` helpers and the behaviour query strings.
- `Pushed` (`facts/shapes/scratch.py`): a hole that holds a `_GenINFO` index and
  reads it as that push in the behaviour that holds the match. It is counted by
  `core/extract/pushed.py` (its order and its refusals), so no fact works out a
  position with byte arithmetic.
- `Each(into=, keyed=)` (`facts/shapes/pieces.py`): the matches as rows, or as
  a mapping keyed by one hole. A key that reads two ways refuses. With these,
  the record comes straight from the holes, and a `record=` callback is needed
  only where the record is not the holes.
- `Int()` / `Number()` take no bounds by default. A bound is written only where
  the game's code fixes it. A piece that matches twice once its bound is gone
  gets more context, not the bound back.
- `Formula` and `Spliced` (holes that read code as written) move to
  `facts/shapes/written.py`, which keeps `holes.py` under its size cap.

## Proof

Each conversion is checked with `extract --facts-only` on the archived 1.24, 1.22 and 1.00 bundles (`--archive-root` as an absolute path: a relative one, run from a code copy, reads the Steam build for every label),
run from a copy of `main`'s code and again from the branch's. The two
`_customblocks.json` files are compared fact by fact.
