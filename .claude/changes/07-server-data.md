---
task: 7
bump: minor
format: true
renderer: false
---
- **The bot reads the game's server.** `server fetch` signs a dedicated
  email-and-password account in (credentials in
  `idleon-server-credentials.toml` beside the checkout, under the wiki
  uploader's rule) and reads the two game-wide Firestore documents every client
  reads, `_vars/_vars` and `_TOURNAMENT/_TOURNAMENT`, with one `GET` each.
  Nothing per-player is read, nothing is written, no callable function is
  called. `--anonymous` reads without the account: `_vars` answers (78 fields);
  `_TOURNAMENT` refuses, HTTP 403. `server show` describes the newest snapshot.
- **`archive-server/`** keeps one snapshot per run, named by the UTC minute,
  each document verbatim as Firestore's REST API returned it or the refusal it
  gave, with the sha256 of the installed `N.js`; and the host's `firebase.js`,
  once per content. The first snapshot, 2026-09-28 23:20 UTC, holds `_vars`
  (`GameVERSION` 141) and the `_TOURNAMENT` refusal.
- **The bridge is mapped.** All 174 handlers `firebase.js` defines -- 156 of
  them called by `N.js` -- are classified by source and scope: 28 game-wide,
  60 per-player, 64 actions, 22 client (`core/server/bridge.py`, and
  `.claude/context/state/server-bridge.md`). A fetch reports any handler the
  installed `firebase.js` gains or loses.
- **Three repositories, category `Server`:** `ServerVarRepo` (78 variables on
  1.22), `TournamentShopItemRepo` and `TournamentLevelUpRepo` (a companion's
  `CompanionDB` row, base price and price in stars, the shop day, and when the
  server was read). A new extraction pass writes the newest snapshot taken
  against a bundle as `_server_vars` and `_server_tournament`; a build with no
  snapshot, or a document the server refused, has no section and the
  repository is skipped. The tournament repositories are skipped until the
  first signed-in fetch holds `_TOURNAMENT`.
- **The harness answers `N.js`'s server calls** by running the kept
  `firebase.js` on a stubbed Firebase SDK over a snapshot. The 14 rule
  functions that read server variables now evaluate; a call using a getter the
  snapshot cannot answer counts as invented. `Minehead("MaxHP_Opp", t, 0)` from
  the snapshot's `A_MineHP` (1.01) matches the rule's arithmetic for t = 5 and
  12. No rule function reads `getShopData`; its 11 call sites are event
  handlers.

`format` measured: 1.22 exported with `26a6426` and with this branch over the
same sections. The new export adds `list/Server/ServerVarRepo.json`,
`repo/Server/ServerVarRepo.json`, `ts/data/ServerVarRepo.ts` and
`ts/model/serverVarModel.ts`; the other 1,088 files are byte-identical.

`renderer` measured: 1.22 deciphered with `26a6426` in the main checkout and
with this branch over the scratch copy of its sections; `_rules.json` and every
other file are byte-identical.

Extraction of 1.22 with this branch: 321 extracted (320 before, the new one
`_server_vars`, 78 entries), 47 empty, 353 not data; every other section file
byte-identical.

Suite: worktree, `-m "not archive and not slow"`: 3793 passed, 191 skipped,
1 failed, with THE REAL CORPUS WAS NOT CHECKED. Against a scratchpad copy of
the main checkout's `generated/` through a `sitecustomize` that repoints
`idleonwikibot.paths`: `4101 passed, 2 skipped, 2 failed` -- `test_paths`,
which asserts `generated/` sits in the checkout and fails only because the copy
does not, and `test_wiki_titles` on `Template:CompanionTable/price`, Task 3's
known failure on `main`. `ruff` 1 and `mypy` 80 in 7 files are the counts on
`main` before this branch; none is in a file it touches.
