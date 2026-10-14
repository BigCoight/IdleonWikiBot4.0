# Task W58 — Tournament shop: how it works, and its history

**Model:** Opus · **Size:** L · **Touches:** a new subject (`subjects/`) and its `Module:<Subject>`, its data pages, two new articles, `docs/publishing-to-the-wiki.md`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) and [`docs/adding-a-wiki-table.md`](../../docs/adding-a-wiki-table.md) first.** Subjects follow the subject form (`new-subject`, generated once, then the wiki's). **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer asked (2026-10-14, through the Master Architect)

The tournament shop on the wiki, as two pages:

1. **How the shop works**: the price rule (base price and discount) and what can appear, with today's offer as a small dated example.
2. **History**: the latest offer, and statistics from the history: how often each companion appears, how often and how deeply it is discounted, the gaps between appearances; graphs once there are enough days.

## The data

- `TournamentShopItemRepo` and `TournamentLevelUpRepo` (`repos/server/`): in the 1.22 export, five rows per day, from the signed-in snapshot.
- **Bot Task 34** ([brief](34-record-the-tournament-shop-every-day.md), being scoped) adds `TournamentShopHistoryRepo`: one row per day per companion, recorded daily by a GitHub workflow into `archive-server/tournament-history.jsonl`. **Page 2 waits for it**; page 1 does not.
- The price rule and the pool of what can appear: read from the game's code (a code fact where none exists, built with the Architect: the repository first), never from the snapshot alone.

## Added 2026-10-14: leaderboard history (the maintainer, through the Master Architect)

Page 2 is unblocked: bot Task 34 is merged, `TournamentShopHistoryRepo` is on `main`. Also on `main` (1c7e203c):
`LeaderboardHistoryRepo` (`repo/Server/LeaderboardHistoryRepo.json`): the top three of the three tournament divisions (T0–T2) and three raid tiers (R0–R2), one row per board per day per place, keyed `board:day:place`; fields `board`, `kind` (tournament/raid), `index`, `day`, `place`, `name`, `score` (tournament points; raid pets survived), `petPower` (raid tiebreak; null for tournaments), `pets`, `taken`. A 6-hourly workflow adds readings.

3. **Leaderboards**: the latest top three per board, and their history (who placed, scores over days), on the Tournament page or a subpage (ask). Players' names are published as the game's public leaderboard shows them; nothing else about a player. Statistics counted in the bot, as for page 2. Data gaps go to the Master Architect.

## How it runs

1. **Read-only, a stop**: the price rule's and the pool's code lines; the existing wiki pages naming the tournament (Pets, Events/Shop, Tournament Ring, the Spike Hats) and how they should link; page names and layout drafts on the sandbox at 375 px and desktop.
2. **Page 1**: subject, data page, article on the sandbox; published with the maintainer's go.
3. **Page 2** after Task 34 merges: the statistics computed in the bot from the history repository and published as data (no counting in Lua over raw days); graphs once there are enough days (the maintainer sets how many). Published with the maintainer's go; nothing published automatically.

## Questions for the round (show real rows)

- Page names and where they sit (an article and a subpage, or two articles).
- Which statistics and in what form (table, chart), and from how many days a graph is worth drawing.
- How today's offer is dated and kept current: published by hand on update day, or by Task 32's buttons.

## Acceptance

- Page 1: the price rule and the pool from the game's code, today's offer dated; no error at 375 px or desktop.
- Page 2: the statistics from `TournamentShopHistoryRepo`, each counted in the bot; graphs past the agreed day count.
- No wiki write without the maintainer's go. **CHECK, DON'T RECALL.**
