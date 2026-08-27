---
task: 32
bump: minor
format: false
---
- **`recover` finds a lost build's Steam manifest id, and never downloads
  anything.** The brief said the local depot cache was empty; measured, Steam's
  own cache beside the client holds **667 manifests, two of them for Idleon's
  depot** — the installed build and one from six hours earlier that this machine
  no longer has. That older id is what a download is asked for by, found without
  asking SteamDB. Which build it is cannot be read from the manifest, so it is
  reported as an id and nothing more; the hash decides after a fetch.
- The fetch is `download_depot` in the Steam client's own console, against the
  session already logged in there — nothing installed, no credential typed
  anywhere new. `recover --manifest <id>` states the command, where the download
  lands, and how to identify what arrives. It runs none of it.
- **A build states its own version, and a capture now checks it.** `RANDOlist`
  carries the release banner and the banner names the version —
  `Summer_Event_v1.19`, `Royal_Guardian_v1.20` — and nobody had looked. Found by
  shape, never by index: it sits at row 61 of 115 and moves. `capture()` refuses
  a label the build contradicts, since the archive is committed and has no
  second copy; a hotfix suffix agrees, because `1.20a`'s bundle states `v1.20`
  and correctly. A build whose data names no version is captured and reported —
  an absence is not a disagreement.
- **A capture's label is a release, then `a`, `b`, `c`.** The first build of a
  release carries no letter; every one after takes the next. All seven labels
  already recorded fit, and `1.20` already held exactly `['', 'a']`. The shape is
  enforced where labels are recorded and refused rather than corrected; the
  sequence is offered and not enforced, because the archive lost six of its seven
  captures and `1.20a` is held while `1.20` is not.

Nothing was downloaded and no build was recovered: that step needs the Steam
console and is the maintainer's to run. `format: false` — nothing under
`models/`, `repos/` or `export/` was touched.
