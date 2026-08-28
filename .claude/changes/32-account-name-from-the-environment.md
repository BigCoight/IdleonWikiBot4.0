---
task: 32
bump: patch
format: false
---
- `recover --run` and `sweep` read the Steam account name from
  `$IDLEON_STEAM_USER` when `--username` is not given, so it need not be typed
  and is not stored anywhere in the package. There is no default account: one
  that belongs to somebody else should not be reachable by cloning. The password
  rule is unchanged and stricter -- there is no password argument.
