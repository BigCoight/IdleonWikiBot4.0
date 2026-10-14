# Task 33: Sign in to the game server with a refresh token

**Model:** Sonnet 5.5 · **Effort:** `low` · **Size:** S · **Touches:**
`core/server/auth.py`, `core/cli/server.py`, `tests/`, the server docs

## What and why

The game cannot create new accounts: account creation answers `HTTP Cloud
Function returned an error: {"error":{"message":"Unknown Error","status":"INVALID_ARGUMENT"}}`
(the maintainer, 2026-10-14). So no dedicated email-and-password account can be
made for the bot. Only the Tournament documents (`_TOURNAMENT`) need a sign-in,
which is why `TournamentLevelUpRepo` and `TournamentShopItemRepo` are absent
from 1.22. The maintainer chose to sign in with his **existing,
Google-linked account**. The bot only reads; it never writes.

`core/server/auth.py` signs in with email and password through
`accounts:signInWithPassword` and keeps no token. A Google sign-in cannot run
headless, but Firebase hands a signed-in browser a long-lived **refresh token**.
Firebase's token service, `https://securetoken.googleapis.com/v1/token?key=<API_KEY>`
with `grant_type=refresh_token`, exchanges it for an ID token that Firestore
accepts, using the same public API key.

## What to build

1. **A second credential form** in the same file and under the same rules
   (`check_safe`, never inside a working tree, no value ever printed or quoted):

   ```toml
   refresh_token = "..."
   ```

   Email and password still work. When both forms are present, the refresh token
   is used.
2. **The exchange.**
   - Post the refresh token, take the `id_token`.
   - If Firebase answers with a new refresh token, write it back to the file;
     the file is the one place a secret lives.
   - A rejected token fails with a message saying to take a fresh one, without
     quoting it.
3. **How to get the token**, in the server docs, for the maintainer to do
   himself; no worker handles it:
   1. Sign into the game's web version with Google in a browser.
   2. Open the developer tools, then Application, then IndexedDB, then
      `firebaseLocalStorageDb`, then `firebaseLocalStorage`.
   3. Copy `stsTokenManager.refreshToken` into the file.
   4. Keep the file private. The token signs in as the account, so revoke it
      with a password change, or by signing out of all sessions, if it leaks.
4. **Read only.** Assert in code that the server client issues no write request
   (no `PATCH`, `POST` to Firestore documents, or `DELETE`).

## Acceptance

- A test with a fake token service: the exchange, a rotated token written back,
  a rejected token's message, and no token in any output.
- A test that the client refuses a write method.
- **No worker signs in or touches the real token.** The maintainer runs the
  first real sign-in, and it fetches `_TOURNAMENT`.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
