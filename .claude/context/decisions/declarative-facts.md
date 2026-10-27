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

## Hand readers kept, and why

A reader stays a function when its record needs logic that no declared piece
holds, and that logic serves only this fact. Each stays until a second fact
needs the same piece.

- `dungeon_ranks`: the value is the asset manifest's (the rank icons it ships), not the code's.
- `bell_actions`: tells its two lists apart by what they hold (the texts carry `{`).
- `flurbo_keychains`: tiers are counted from 1 where the code counts from 0, checked against the branch's row count.
- `away_candy_talent`: the items run one past the highest band, which the code reaches by adding 1 after the bands.
- `egg_rules`, `killroy_rule`, `harvest_rules`: a rule's inputs are read from the code of another rule or the expression's own text.
- `anvil_rules`: a rule beside a cap the code writes in several places.
- `obol_rules`: two of its rules are the arguments of one draw.

## Convert later: each needs a piece not yet built

- `companion_odds`: a chain per food tier as rows that carry their tier and a nested list, with the rising-thresholds check (row-level layout).
- `cog_areas`, `upgrade_vault_hints`: branches keyed by a word or a row, read as rows (a keyed-branch reader for string and `||` tests).
- `talent_max_routes`: several `Collect` readings as one list of tagged routes, in the code's order.
- `minigame_upgrades`: the upgrade texts are an array literal indexed inside a longer assignment that the canonical tree does not present as the old reader reads it by text; the minigame names (`Hoops`, `Darts`) are typed beside their cost keys.
- `skill_mastery`: its lists sit at `_GenINFO` positions typed by hand (95 to 113), and its lines come from running the screen's drawing (a list found by the code that reads it, and a drawing runner).

## One-off logic stays a function

Ruled by the maintainer, 2026-10-27, after the first readers were converted. A
piece enters the library only when two facts use it. A reader whose logic no
second fact shares stays a function. It is listed below with its reason, and
uses the shared helpers (screens, pushes, rules, the standard refusal wording,
no invented bounds). A one-off declared piece adds about as much code to the
library as it removes from the fact.
