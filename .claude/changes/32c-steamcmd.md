---
task: 32
bump: minor
format: false
---
- **`recover --run` fetches one build with steamcmd**, so the downloads can run
  unattended after a single interactive login the maintainer performs. Logging
  into the Steam client does not help: its console is a tab in the GUI with no
  stdin. `steamcmd` caches its session, so the password is typed once, by a
  person, and never appears here — `steamcmd_argv` has no password argument.
- It refuses rather than improvises: it will not install steamcmd, and without a
  username it says so. A cached session is a credential, and that is said out
  loud rather than left to be discovered.
- One build per run, not a sweep. Whether Steam still serves a pruned manifest
  is untested, and a sweep interrupted partway would give the build after the
  gap a missing build's letter.
