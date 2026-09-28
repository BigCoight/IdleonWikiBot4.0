# Task 7 — Read the game-server data the client fetches

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** a new
`core/server/`, a CLI command, `harness/`, `outside_data/`

## What and why

`N.js` asks its host for **156 values it does not hold** — `u.getShopData()`,
`u.getLevelUpData()` and the rest are
`window.React.createElement("<name>", args)`, answered by the host app's
`distBuild/static/game/lib/firebase.js` in `app.asar` from the game's Firebase
backend (project `idlemmo`). No capture holds these values, so no rule that reads
one can be evaluated. **The maintainer chose, 2026-09-29, that the bot fetches
them from the server itself**, rather than recording them from a running client.

## What to build

**Part 1 — Map the bridge, offline.** The dispatcher keys each handler by base64
of the name reversed, `=+/ ` stripped: `getShopData` is `E.YXRhRHBvaFN0ZWc`. All
156 names resolve on the 1.22 install. For each: the backend source (Firestore
document, Realtime Database path, callable function, or local), the fields, and
**game-wide or per-player**. Measured so far:

| Getters | Source | Fields |
| --- | --- | --- |
| `getShopData` (rows of `I`,`B`,`A`), `getLevelUpData` (`LI`,`LB`,`LA`), `getShopDay` (`S`), `getTournamentDivReqs` (`R`), `getRaidRewards` (`RR`; `RD`,`RC`,`RL`), and `T`,`C`,`P` | Firestore `_TOURNAMENT/_TOURNAMENT`, via `onSnapshot` | column 2 of a shop row is compared to `getMyStars()` — a price in stars |
| `getServerVarLoad`, `…String`, `…List` | `_vars` | keyed server variables |

Also named in `firebase.js`: collections `_RD_LEAD`, `_RD_UID`, `_T_LEAD`,
`_T_RES_UID`, `_data`, `_vars`; Realtime Database `_guild`, `_data`, `_vars`,
`_tournament`, `_raid`.

**Part 2 — Fetch the game-wide values.** A command that reads only what Part 1
marks game-wide and writes a **dated snapshot**. The values rotate on the server
(the shop is per day), so a snapshot says when it was taken and is never presented
as a fixed table.

**Part 3 — Evaluate what reads them.** `harness/` runs `N.js` offline; it answers
the bridge from a snapshot, so a rule that calls `getShopData` evaluates.

## The account — settled

**A dedicated email-and-password account, made by the maintainer for the bot** (2026-09-29: "whatever account is easiest to maintain"). It signs in headless and renews itself, and keeps the maintainer's own account out of it. Its email and password sit in a credentials file beside the checkout, as `core/wiki/upload.py`'s do — reuse `credentials_home` and `check_safe`, with a file of its own. The maintainer creates the account; the command reads the file; no worker sees either.

## The constraints that shape it

- **Sign-in.** The client's sign-in screen offers **Google, email and password,
  and Apple**; a Steam login arrives as a custom token (`window.stSignIn`), minted
  from a running Steam client. No anonymous sign-in. **Email and password is the
  only path that runs headless without a browser or Steam** — Firebase Auth's
  REST sign-in with the client's public API key, then the ID token on each
  Firestore request, refreshed from the refresh token. **First question:**
  does `_TOURNAMENT` need a signed-in user at all? Ask the maintainer's go before
  making that one unauthenticated read.
- **Credentials follow the wiki uploader** (`core/wiki/upload.py`,
  `credentials_home`, `check_safe`): a file beside the checkout, never in it,
  never printed. **No worker signs in or handles the maintainer's account.** The
  live fetch is a command the maintainer runs; everything else is built and
  tested against recorded responses.
- **Read-only, game-wide only.** Nothing per-player, nothing written, no
  purchase or registration handler called, a request rate a client would make.

## Already decided

The maintainer's choice of a server fetch. Decision 22 — an unknown field is
named as unknown. Repositories first: what the wiki needs from a snapshot
reaches it through a repository.

## Acceptance

- All 156 bridge names mapped in `.claude/context/state/server-bridge.md`, each
  with source, fields and game-wide or per-player.
- The fetch command, tested against recorded responses; its first live run is
  the maintainer's, and the snapshot it writes is described, not assumed.
- A rule reading `getShopData` evaluated in `harness/` from a snapshot.
- Tests, `ruff`, `mypy --strict` clean outside Task 3's known errors.
