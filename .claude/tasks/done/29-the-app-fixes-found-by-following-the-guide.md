# Task 29: The app fixes found by following the maintainer's guide

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** L · **Touches:**
`core/app/capture_view.py`, `facts/shapes/offer.py`, `facts/shapes/writer.py`,
`core/app/labelling_view.py`, `core/store/update_report.py`, `core/cli/`,
`core/coverage/not_yet_read.py` and an overrides file, `core/store/latest.py`,
`facts/weeklyboss/weekly_shop_picks.py`, their tests, `docs/maintaining.md`

Task 27's worker wrote `docs/maintaining.md` by following every step in the app
on 1.22, and filed what the app made harder than a guide can fix. Each premise
below was checked against main's code at numbering (2026-10-07). The parts are
independent; commit each when green. Where a fix changes a step,
`docs/maintaining.md` changes with it.

## Part 1: the capture view

### What was measured (2026-10-07, 1.22, the app served from the main code)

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

### To build

- `?rule=` resolves a `Function.Function` rule to the function's body.
- `?find=` names each function it lists: its block name, or its behaviour and
  event, as `/handlers` does. It says when it stops at its limit.
- A capture from `?rule=F.K` saves `at=Branch("F", "K")`; from a handler or a
  `?find=` body, with the anchor the view offers. The saved test reads the fact
  the way the extraction does.
- A keyed-chain offer: `S == n ? value` (and `&&` arms) read as `{n: value}`,
  with `Fills` for a chain whose arms fill a text's marks.


## Part 2: the update report, `/label`, "Not yet read", `latest/`, and the weekly picks

### What was measured (2026-10-07, 1.22)

**No build has an update report.** `/report` says "No build has an update report
yet: `update` writes one", and 0 of 53 exported builds hold
`update_report.json`. `update` on the installed 1.22 stops at "already
captured" and writes nothing. `--force` captures into `archive/` again.
A report built from the same functions `update` calls
(`build_changelog`, `build_report`) renders on `/report` for 1.22. Its 25
"repositories with new problems" are every problem 1.22 has, because 1.21's
export holds no `problems.json`.

**`/label` cannot reopen a repository it has just saved.** After a save of
`BugNestRepo`, `/label?repo=BugNestRepo` answers "No repository named
'BugNestRepo'" until the app restarts.

**Nothing sets aside a "Not yet read" entry that is not data.** 19 of 114
tables on 1.22 are translations and dialogue (`*LANG`, `NPCdialogue*`). 5 of the
code list's top 20 are not data (`docs/app.md`). Both come back on every build.

**`latest/` is refreshed by hand between patches.** `core/store/latest.py`
says it "is refreshed as a step of the capture, never by hand", and only
`update` calls `refresh`. 5 of the last 6 commits touching
`generated/exported/latest/` were refreshes after a merge (`a191509d`,
`5258d710`, `0928caff`, `45477ffd`, `ef7ab46d`).

**`weekly_shop_picks` writes `picks` in set order.** It builds the dict from
`for prefix, at in set(GIVE.findall(screen))`. Two reads of 1.22 gave
`EquipmentStatues, FoodG` and `FoodG, EquipmentStatues`. `a191509d` committed
`latest/` with "WeeklyShopPickFacts rows reordered, values unchanged".

### To build

- A way to write `update_report.json` for a build already captured, without
  capturing again. Say in the report when the previous build has no
  `problems.json`.
- The labelling view reads the repository list again after a save.
- An overrides file listing sections and code entries that are not data, each
  with its reason. Entries listed there are left out of the lists and counted,
  as screen positions are.
- A command, or an `export` flag, that mirrors a build onto `latest/`.
- `weekly_shop_picks` reads its picks in code order.

