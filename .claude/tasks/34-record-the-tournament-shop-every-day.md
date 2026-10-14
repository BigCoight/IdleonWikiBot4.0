# Task 34: Record the tournament shop every day

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M · **Touches:**
`core/server/`, `core/cli/server.py`, a history repository and model,
`.github/workflows/`, `archive-server/`, `tests/`, the server docs

## What and why

The maintainer, 2026-10-14: record the tournament shop's daily offer in a compact
form, without his PC on, so the wiki can later show how often each companion
appears and is discounted, with graphs. The server only shows the current day,
so a day not recorded is lost.

What exists today:
- `server fetch` signs in with the refresh token (Task 33) and writes a full
  snapshot;
- `TournamentShopItemRepo` and `TournamentLevelUpRepo` give one day's five rows
  each (`companion`, `companionId`, `basePrice`, `price`, `shopDay`, `taken`).

The repository is private and will become public. The maintainer accepts the
token living as a GitHub secret.

## What to build

1. **`server record`.** Sign in, read `_TOURNAMENT`, and append **one line per
   shop day** to `archive-server/tournament-history.jsonl`. Each line holds:
   - the shop day and the time it was taken;
   - each shop row: companion id, base price, price, discounted (yes or no);
   - each level-up row.

   Running it twice in a day adds nothing. A missed day is absent, never filled
   in. Keep the lines compact: about 1 KB a day.
2. **A daily GitHub Actions workflow**, `.github/workflows/tournament-record.yml`:
   - **Triggers:** `schedule` (daily, at a time after the shop's daily reset;
     work out when from the shop-day field) and `workflow_dispatch` only.
     **Never `pull_request` or `pull_request_target`**, so the secret is safe
     once the repository is public.
   - **Steps:** install only what `server record` needs, write the credentials
     file from the `IDLEON_REFRESH_TOKEN` secret at run time (never echoed,
     outside the checkout), run `server record`, and commit
     `tournament-history.jsonl` when it changed.
   - Least permissions: `contents: write` only.
3. **`TournamentShopHistoryRepo`**, built from the history file: one row per day
   per companion, keyed `day:companionId`. It carries price, base price, and
   discount, plus the shop day. It is the source for the wiki's statistics.
4. **Docs**, for the maintainer to do himself:
   - add the `IDLEON_REFRESH_TOKEN` secret in the repository settings;
   - run the workflow once by hand;
   - what to do when a run fails (a token revoked means paste a fresh one).

## Acceptance

- `server record` tested against a fake server: append, the same day twice,
  a new day, and a refused sign-in. No token appears in any output.
- The workflow file is checked by a test: only `schedule` and
  `workflow_dispatch` triggers, `contents: write`, and the secret never printed.
- `TournamentShopHistoryRepo` builds from a fixture history.
- **No worker signs in, pushes, or sets a secret.** The maintainer pushes,
  adds the secret, and runs the first workflow.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
