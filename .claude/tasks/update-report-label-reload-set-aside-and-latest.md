# A report for a captured build, `/label` seeing its own saves, setting a "Not yet read" entry aside, a `latest/` command, and `weekly_shop_picks` in code order

**Model:** Opus · **Effort:** `medium` · **Size:** M · **Touches:**
`idleonwikibot/core/store/update_report.py`, `idleonwikibot/core/cli/` (a
command or flag), `idleonwikibot/core/app/labelling_view.py`, `idleonwikibot/core/coverage/not_yet_read.py` and an overrides file,
`idleonwikibot/core/store/latest.py`,
`idleonwikibot/facts/weeklyboss/weekly_shop_picks.py`, their
tests

Five gaps found by following the maintainer's guide (`docs/maintaining.md`) in
the app on 1.22. Each is independent.

## What was measured (2026-10-07, 1.22)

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

## To build

- A way to write `update_report.json` for a build already captured, without
  capturing again. Say in the report when the previous build has no
  `problems.json`.
- The labelling view reads the repository list again after a save.
- An overrides file listing sections and code entries that are not data, each
  with its reason. Entries listed there are left out of the lists and counted,
  as screen positions are.
- A command, or an `export` flag, that mirrors a build onto `latest/`.
- `weekly_shop_picks` reads its picks in code order.
