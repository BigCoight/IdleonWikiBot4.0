# The game server's values

Read for anything that reads the game's Firebase backend, the server archive, or
the harness's bridge. **Numbers are assigned at merge** -- other workers were
live when these were taken, so they are listed unnumbered.

---

**The bot reads game-wide server values itself, from Firestore over REST.**
*(The maintainer, 2026-09-29, before Task 7.)*
- Recording them from a running client was the alternative; the server fetch is
  reproducible and needs no client.

**A dedicated email-and-password account signs in; the fetch reads `_vars`
anonymously as well.** *(The maintainer, 2026-09-29: "whatever account is
easiest to maintain".)*
- Measured with the maintainer's go, one unauthenticated read each:
  `_vars/_vars` answers (HTTP 200, 78 fields); `_TOURNAMENT/_TOURNAMENT` refuses
  (HTTP 403 `PERMISSION_DENIED`). The account is needed for the tournament
  document only.
- Credentials sit in `idleon-server-credentials.toml` beside the checkout, under
  the wiki uploader's rule (`credentials_home`, now taking a file name, and
  `check_safe`). One sign-in per run and no refresh token on disk: a run takes
  seconds and the ID token lasts an hour, so a stored token would be a second
  secret for no run that needs it.

**What is fetched: `_vars/_vars` and `_TOURNAMENT/_TOURNAMENT`, nothing else.**
- Leaderboards (`_T_LEAD`, `_RD_LEAD`) and finals (`_T_RES_F<div>`) are
  game-wide documents but hold other players' names and results, and the wiki
  has no use for them. The server clock is a callable function, not a read.
  Stated as a default in the question round and not overruled.

**Snapshots live in `archive-server/`, a sibling of `archive/`, committed.**
*(The maintainer: "this is game information and not outside data".)*
- A sibling rather than `archive/server/`, because every reader of `archive/`
  lists its folders as build hashes.
- One file per run, named by the UTC minute, each document **verbatim** as REST
  returned it, or the refusal it gave. Verbatim keeps the integer/double
  distinction and the server's `updateTime`; decoding is a pure function over
  it. Stated as the recommendation and not answered, so it stands.
- A snapshot is paired with a build by the sha256 of the `N.js` installed when
  it was taken.

**The harness answers the bridge with the host's own `firebase.js`.**
*(The maintainer: "Can we use the latest firebase.js".)*
- The runner loads `firebase.js` unchanged on a stubbed Firebase SDK, so the
  game's own code decides which field each getter returns -- including the
  shop's zip of `I`, `B`, `A` and its length check.
- The copy used is the one the snapshot names, kept once per content in
  `archive-server/firebase/` by each fetch. It runs without the game installed.
- A call using a getter the snapshot cannot answer -- per-player, an action, or
  a game-wide document the snapshot lacks -- counts as invented, like an
  attribute.

**Part 3 evaluates the server-variable rules; the shop reaches the wiki through
repositories.**
- No `_customBlock_` rule reads `getShopData` or any tournament getter; its 11
  call sites are in four event handlers. 14 rule functions read
  `getServerVarLoad*`, and those are what the harness evaluates from a snapshot.
- *The maintainer: "I need these to be repos as they contain important
  information", and on being told the session rules file a new repository as a
  new task: "Build them inside Task 7".* `ServerVarRepo`,
  `TournamentShopItemRepo` and `TournamentLevelUpRepo`, category `Server`.

**The repositories read sections an extraction pass writes from the newest
snapshot taken against the bundle.**
- `_server_vars` and `_server_tournament`, one per document read, each carrying
  `taken` and `updated`. A build no snapshot was taken against, and a document
  the server refused, get no section, and the repository is skipped as any
  repository without its section is.
- **A build's derivation therefore reads `archive-server/` as well as its bundle
  and pak.** It stays a function of its inputs -- two runs over the same inputs
  agree -- but a new snapshot for a build changes that build's next derivation.

**Sign-in by refresh token (the maintainer, 2026-10-14).**
- `read_credentials` returns a `Credentials` dataclass (path, email, password,
  refresh_token; `repr` shows none), so the token-wins rule and the write-back
  path live in one place.
- `refresh_token` is accepted at the top or under `[server]`; alone it is a valid file.
- A rotated token replaces the `refresh_token` line by regex and an atomic
  `os.replace`, keeping comments and key order; on failure the run continues
  with a warning that quotes nothing.
- The read-only guarantee is `firestore.read_only(opener)`: a non-`GET` to
  `firestore.googleapis.com` raises; Auth POSTs pass. `fetch.run` wraps its opener.

## Task 34: recording the tournament shop

*The maintainer, 2026-10-14, answering the question round.*
- **A line stores the `CompanionDB` index**, as the server sends it. The id
  behind an index is the build's to say, so `TournamentShopHistoryRepo` maps it
  and the runner needs no generated data.
- **A discount is derived** (`price < base`), not stored: the flag repeats two
  numbers already in the line.
- **The workflow runs every six hours**, with the shop day as the dedupe key.
  The reset time is not known to the minute (one signed-in snapshot: `S` 238 read
  06:11 UTC, document `updateTime` 2026-10-13 20:27 UTC); `at` and `upd` on the
  recorded lines settle it.
- **Both times are stored**: `at`, the run's time, and `upd`, the document's
  `updateTime`.
- **`server record` reads only `_TOURNAMENT` and writes no snapshot**, because a
  snapshot needs the installed game (`fetch.installed`) that the runner lacks.
- **The history repository covers the shop only.** A level-up can name a
  companion the shop also offers, so one `day:companionId` key cannot hold both.

## Leaderboards (supersedes "leaderboards are not fetched")

Named results are recorded by the maintainer's choice (2026-10-14).
- **Addressing.** `_T_LEAD/T<n>` and `_RD_LEAD/R<n>` are one document per division
  or tier index (`n` in 0..2), read by the client's init loop; `n` is not the day.
  The day is `T` / `RD` from `_TOURNAMENT`, read in the same run.
- **Read only while registration is open** (`C` / `RC` false); closed boards show
  the previous standing.
- **Entries.** Tournament `[name, points, pets...]`, raid `[name, pets survived,
  "a;b;c"]`. No POW value is stored by the client; the pet list is kept instead.
- **Pets are numbered.** Each pet token gets a number in
  `archive-server/leaderboard-pets.json`; lines hold numbers, which keeps the
  history small. The table only grows.
- **Append rule.** A line is added when a board's top three differs from its last
  line; a final standing is the last line for its day.
