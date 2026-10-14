# Task 35: Record the top three of every leaderboard

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S · **Touches:**
`core/server/` (fetch and record), `core/cli/server.py`, a leaderboard history
repository and model, `tests/`, the server docs

## What and why

The maintainer, 2026-10-14, chose to record named leaderboard results, knowing
the repository will become public. On every 6-hourly `server record` run (Task
34's workflow), the bot keeps the top three of **six boards**:
- **tournament divisions:** Bronze, Silver and Gold;
- **raid tiers:** Beginner, Veteran and Nightmare.

That is 18 names per scan. For each place it keeps the **name** and the
**points**, and for raids also the **POW tiebreaker value**.

`core/server/bridge.py` lists the boards as game-wide documents the bot
deliberately did not read until now: `_T_LEAD/T<n>` (tournament, `n` the
tournament day, 238 on 2026-10-14) and `_RD_LEAD/R<n>` (raid, `n` the raid day,
114). Where the divisions and tiers sit (separate documents, or fields in one)
and which field is POW are in `archive-server/firebase/<hash>.js` and the
client's leaderboard code. Read them; don't guess.

## What to build

1. **Reading the boards.** Add `_T_LEAD/T<n>` and `_RD_LEAD/R<n>` for the current
   day to what `server record` reads, with `n` taken from the documents it
   already reads. Read only, like the rest.
2. **Compact history.** Append to `archive-server/leaderboard-history.jsonl` one
   line per board per day when the board's top three changed since its last
   line. Each line holds the board, the day, the time taken, and three entries:
   `[name, points]` for a tournament, `[name, points, pow]` for a raid. A
   finished board's final standing is the last line for its day. A board that
   cannot be read is skipped, never filled in.
3. **The workflow commits the new file** too (`tournament-record.yml`, beside
   `tournament-history.jsonl`).
4. **`LeaderboardHistoryRepo`**, one row per board per day per place, with name,
   points and POW (raids). It is the source for the wiki.
5. **Docs:** add one line to the server docs saying named results are recorded
   by the maintainer's choice.

## Acceptance

- Tests against a fake server: six boards read; a changed top three appends; an
  unchanged one doesn't; an unreadable board is skipped.
- The field mapping (division and tier, points, POW) is cited to the client code
  it was read from, in the module's docstring.
- **No worker signs in or pushes.** The maintainer runs the workflow once
  after the merge.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
