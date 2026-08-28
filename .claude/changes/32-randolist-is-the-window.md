---
task: 32
bump: minor
format: false
---
- `sweep` no longer takes its window from a date. It walks the depot's history
  newest first and stops at the first build whose `RANDOlist` states no version,
  which is the edge of the era the game names itself in. A date was a guess
  about where that edge is; the banner is not.
- A build that states no version is not captured. It is asked before anything is
  exported or deciphered for it, so the edge costs a download and an extract
  rather than four minutes of work that is then thrown away.
- `--years` survives as an optional bound for a run somebody wants to keep short.
