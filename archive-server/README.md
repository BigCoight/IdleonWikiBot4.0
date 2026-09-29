# What the game's server said

Game information that is not in any build's bundle, read from the game's own
Firebase backend (project `idlemmo`) by `python -m idleonwikibot server fetch`.
Like `archive/`, nothing can make it again: the server moves on, and a reading
not kept is gone.

## Files

- `<YYYY-MM-DDTHHMM>Z.json` -- one snapshot per run, named by the UTC minute it
  was taken. Each document read is kept **verbatim** as Firestore's REST API
  returned it, typed values and `updateTime` included; a document the server
  refused is kept as the refusal it gave. `bundle` is the sha256 of the `N.js`
  installed at the time, which is what pairs a snapshot with a build.
- `firebase/<sha256[:12]>.js` -- the host app's `firebase.js`, one copy per
  content. It is the code that reads these documents in the client, and the
  harness runs it to answer `N.js`'s server calls offline.

## What is read

Only game-wide documents, which every client reads and which hold nothing about
one player: `_vars/_vars` (the server variables) and `_TOURNAMENT/_TOURNAMENT`
(the tournament shop, its level-ups, the tournament and raid days). The first
answers without an account; the second needs the bot's own signed-in account.
Every other source the client reaches, and why it is not read, is in
`.claude/context/state/server-bridge.md`.

## What a snapshot can and cannot prove

- **It is a reading at one moment, never a fixed table.** The shop rotates by
  day and the server variables change without a patch.
- **One account's view of game-wide documents.** Those are the same for every
  player by construction, so one reading stands for all of them.
- **The bundle hash says which build was installed when it was read**, not that
  every player was on that build.

## `2026-09-28T2320Z.json`

The first snapshot, taken without an account: `_vars/_vars` answered (78
fields, `GameVERSION` 141); `_TOURNAMENT/_TOURNAMENT` refused, HTTP 403
`PERMISSION_DENIED`. It is what showed that the tournament document needs a
signed-in user.
