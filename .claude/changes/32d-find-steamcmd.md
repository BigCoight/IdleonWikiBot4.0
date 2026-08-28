---
task: 32
bump: patch
format: false
---
- **`recover --run` finds steamcmd where people actually put it.** It ships as a
  zip with no installer, so unzipping it leaves nothing on `PATH` — and the
  finder only asked `PATH`, so it would have reported steamcmd missing while it
  sat in `C:\steamcmd`. It now tries the conventional locations too, and
  `--steamcmd <path>` always wins, because a convention is not a rule.
- When it is genuinely absent the refusal says how to install it, in four steps,
  and says why typing `steamcmd` does nothing.
