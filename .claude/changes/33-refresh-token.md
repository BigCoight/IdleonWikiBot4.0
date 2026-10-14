---
task: 33
bump: minor
format: false
renderer: false
---
- **`server fetch` signs in with a refresh token.** `idleon-server-credentials.toml`
  accepts `refresh_token = "..."` beside the email-and-password form, and the
  token wins when both are present. Firebase's token service exchanges it for an
  ID token; a rotated token is written back to the file, and a rejected one is
  reported by Firebase's reason with a request for a fresh one, never quoting it.
  How to take the token is in `docs/commands.md`.
- **The server client refuses writes.** Any non-`GET` request to Firestore raises.

`format` measured: no exported data is touched; only `core/server` and
`core/cli/server.py` change.
