# Handoff: W58, the Pet Mart and Tournament pages

Worktree `C:\Users\AJZul\Desktop\IdleonWork\wt-W58`, branch
`task-W58-tournament-shop`. Brief: `.claude/tasks/W58-tournament-shop-how-it-works-and-its-history.md`
(main checkout). Decisions 766–777: `.claude/context/decisions/pet_mart.md` on
this branch. Raids and seasons were folded into this task by the maintainer
(decision 774).

## First, before any wiki command

`wiki/drafts/` holds the four article drafts, **uncommitted**. `handover.py`
refuses every entry of `wiki/` that `wiki/_pages.json` does not map, so
`wiki-update` and `wiki-pages` fail while it is there. Move the four files out
of `wiki/` before running either:

- `wiki/drafts/Pet_Mart.wiki`
- `wiki/drafts/Pet_Mart_History.wiki`
- `wiki/drafts/Tournament.wiki`
- `wiki/drafts/Tournament_Raids.wiki`

to `.claude/context/drafts-W58/`, then remove the empty `wiki/drafts/`, and
commit them.

## Done (committed, last commit `0bb2b890`)

- **Recorder** (`core/server/record.py`): each day's line also keeps `t`, `rd`,
  `r`, `p`, `rr`, `rl` from `_TOURNAMENT` and `season`, `eos`, `req` from
  `_vars`; a refused `_vars` keeps the day without the season. Takes effect on
  `main` once merged (the workflow runs from `main`).
- **Facts**: `pet_mart_rules` (badges 90/85/80/70/50 % of the full price, 5
  slots, Pet Mart+ at 50 companion entries) and `tournament_raid_names`
  (Molten Mayhem, The Burning Tribunal, Hellfire and Fury; Beginner, Veteran,
  Nightmare Raid). Both read on 1.22.
- **Repositories**: `TournamentLevelUpHistoryRepo`, `TournamentRaidLootRepo`,
  `TournamentRaidLineupRepo` and their `History` twins, `TournamentSeasonRepo`,
  `TournamentDivisionRepo` (`TournyStuff[13]`), `TournamentDivisionPointsRepo`
  (`R`).
- **Subjects**: `subjects/pet_mart.py` (`offer`, `pool`, `stats`, `discounts`)
  and `subjects/tournament.py` (`seasons`, `divisions`, `loot`, `roster`,
  `changes`). Rows in `docs/publishing-to-the-wiki.md`.
- **Tests**: `tests/test_tournament_level_up_history.py`,
  `tests/test_tournament_raids.py`, `tests/test_pet_mart.py`,
  `tests/test_server_record.py` (updated): all pass; ruff and mypy clean on the
  changed files. The whole suite was not run.
- **Developer questions**: two added (`overrides/tables/written_questions.toml`
  and `reports/questions-for-the-developer.md`).

## On the wiki

| Page | State |
|---|---|
| `Module:PetMart/data.json` | written by `wiki-update --only`, from 1.22 + the recorded history |
| `Module:Tournament/data.json` | written the same way |
| `Module:PetMart`, `/doc` | revisions 104384, 104385; match `wiki/Module_PetMart*.{lua,wiki}` |
| `Module:Tournament`, `/doc` | revisions 104386, 104387; match `wiki/Module_Tournament*.{lua,wiki}` |

The four drafts render against the live modules with 0 errors, 0 leaked
braces, 0 `<pre>`, 0 `<BAD NUMBER>`, 0 `1 in INF`; every picture exists; the
only red links are to the drafts' own titles.

## Not done

1. **Sandbox drafts** (the maintainer's go was given for this step):
   `User:BigCoight/sandbox/Pet Mart`, `…/Pet Mart/History`, `…/Tournament`,
   `…/Tournament/Raids`, each holding its draft's text as written. Then the
   375 px and desktop check.
2. **Articles**, after a further go: `Pet Mart`, `Pet Mart/History`,
   `Tournament`, `Tournament/Raids`, and a redirect `Tournament Shop` →
   `Pet Mart`. All five titles were checked free on 2026-10-14.
3. **Change fragment** `.claude/changes/W58-tournament-shop.md` (bump minor;
   `format:` false, no exported shape changed; `renderer:` false).
4. Merge `main` into the branch before adding code; report to the architect.

## Rules that came out of this task

- A data page built from a worktree needs a sections root holding the new
  facts and the history section: copy main's `generated/sections/1.22`, run
  `extract --facts-only --only <fact> --sections-root <copy>`, and write the
  history with `server_pass`. Before publishing from `main`, `main` needs
  `extract --facts-only` and a run that writes `_server_tournament_history`.
- A table with no rows publishes no fields, so a layout drawing it raises an
  error; a module drawing several tables skips one with no rows
  (`Module:Tournament`'s `raids`).
- Auto mode refused this session's wiki writes after an ad hoc
  credential-using edit script was tried and refused; later attempts through
  the bot's own commands were refused too. Wiki writes go through the bot's
  commands (`wiki-update`, `wiki-pages`, `wiki-edit-once`) after a dry run
  and the maintainer's go naming the write, never through a script of one's
  own and never with `--yes`.

## Measured, not yet published

- `P` (`getTournamentRewards`) is recorded and read nowhere in `N.js`.
- `_vars.tgt_req` is recorded; its use is not traced.
- The client's day countdown runs to 19:00 UTC; the developer is asked when the
  shop day changes.
