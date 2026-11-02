# Task W96 — Tournament: one reading per build, past seasons kept

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-24: `Tournament/Raids` changed the raid titles but not their contents or odds, and season 6 was not detected, so the season 5 rows were overwritten.

## What happened

The 1.24 send (2026-10-22 06:33 UTC) built `Module:Tournament/data.json` from two readings taken at different moments of the season change:

- the server snapshot of 2026-10-22 04:26 UTC: `RaidLoot` already the new raids (45, 37, 178), `tgt_season` still 5;
- the newest tournament record then, day 246 (2026-10-21): `rr` / `rl` still season 5's raids (170, 172, 173).

The server moved to season 6 at about 21:13 UTC (`tournament-history.jsonl` day 247: season 6, new `eos`, `rr` `45,10` …). `subjects/tournament.py` takes the season from the snapshot's `tgt_season`, the titles from `RaidLoot`, and the contents and odds from the history: three sources, no check that they agree.

## The work

- **One reading, the GitHub Action's record first.** The season, raid titles, contents and odds of a build come from one reading: the newest of the hand-taken snapshot (`server fetch`) and the tournament record the Action appends every 6 hours (`.github/workflows/tournament-record.yml`, `server record`, `archive-server/tournament-history.jsonl`, which carries `season`, `eos`, `rr`, `rl`). Usually the Action's is newest, so a season change needs no hand snapshot. Never mixed.
- **The Raid column of the changes table** carries each row's raid name again (the send of 2026-10-24 dropped it: `raid goes from a value to none`).
- **Seasons append.** A season number not yet seen adds its row; a past season's row, raids and odds are never rewritten. The Raids by Season table keeps each season's raids as recorded.
- **A refusal before a send.** Data whose raid titles name other raids than the odds is refused, with both readings named.
- **`test_declared_subjects[Tournament]`** fails on main: `seasons.start` and the raid first-place fields are empty. Fix the cause.
- Test with the readings of 2026-10-22 (04:26 snapshot, days 246 and 247) as a fixture: the result is season 6 with its own raids, season 5 kept.

## Acceptance

`Module:Tournament/data.json` built from today's readings shows season 6 with its raids, contents and odds, and season 5 as it was; the send needs the maintainer's go. Tests check invariants. **CHECK, DON'T RECALL.**
