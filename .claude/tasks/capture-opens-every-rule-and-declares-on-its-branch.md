# The capture view opens every rule, names what `?find=` lists, saves a rule's fact on its branch, and offers a keyed chain

**Model:** Opus · **Effort:** `medium` · **Size:** M · **Touches:**
`idleonwikibot/core/app/capture_view.py`,
`idleonwikibot/facts/shapes/offer.py`, `idleonwikibot/facts/shapes/writer.py`,
the capture page, `tests/test_capture_view.py`

## What was measured (2026-10-07, 1.22, the app served from the main code)

**A rule named after its function does not open.** `/rules` links every rule to
`/capture?rule=<name>`. For the 100 of 1,722 rules whose name is
`Function.Function` (`Dungon.Dungon`, `CommaNotation.CommaNotation`,
`totalcointypes.totalcointypes`, ...), all 100 answer `no branch '<Function>`.
A `Function.Key` rule (`Tower2Stats.BaseTowerCost`) opens.

**`?find=` lists functions without names, and at most 40.**
`/capture?find=_NumberOfEnemiesTEMP` lists 40 functions as `#1 (930 bytes)`,
`#2 (17785 bytes)` ... with no name. `CreateMonster`, which holds that string,
is not the first, and finding it means opening each in turn.
`/capture?find=CurrentMap` stops at 40 functions without reaching `Dungon`.

**A fact captured from a rule is saved on the whole file.** The view says "No
anchor: declared on the rule's own branch". The save then writes
`at=WHOLE_FILE` with no anchor (`tower_base_costs`, captured from
`Tower2Stats.BaseTowerCost`). Read on 1.22, that fact took **67.4 s**, building
the canonical tree of the whole bundle. The slowest declared fact takes 16.1 s
(`scene_monsters`). The written test passes, because it reads a snippet. The
same pieces declared `at=Branch("Tower2Stats", "BaseTowerCost")` read the same
record on 1.22 in 3.9 s, most of it finding the block definitions, which a
facts pass shares.

**An equality chain has no list shape.** `t == 0 ? 2 : t == 1 ? 4 : ... : t == 8
? 125 : 1` is offered as pieces with 16 holes. The tower indexes have to be
unticked one by one and the nine costs named one by one, and the record is nine
fields rather than `{0: 2, 1: 4, ...}`. The threshold-chain offer refuses it
("compares nothing against a number"). The `Fills` shape (`facts/shapes/fills.py`)
reads exactly this keyed form for screens' `$` chains, and the view does not
offer it.

## To build

- `?rule=` resolves a `Function.Function` rule to the function's body.
- `?find=` names each function it lists: its block name, or its behaviour and
  event, as `/handlers` does. It says when it stops at its limit.
- A capture from `?rule=F.K` saves `at=Branch("F", "K")`; from a handler or a
  `?find=` body, with the anchor the view offers. The saved test reads the fact
  the way the extraction does.
- A keyed-chain offer: `S == n ? value` (and `&&` arms) read as `{n: value}`,
  with `Fills` for a chain whose arms fill a text's marks.
