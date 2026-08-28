---
task: 32
bump: minor
format: true
---
- A capture records the Steam depot manifest it came from, in `versions.toml`
  and in the register. The hash says which build a capture is; only the manifest
  says where to get those bytes back, and it is what lets a long fetch resume.
- `sweep` walks the depot's history oldest first -- two years is 99 of its 225
  manifests -- capturing each build under its hash and naming the whole run in a
  second pass. A build states its release and not its hotfix, so a label is a
  fact about an ordered run rather than about one build.
- An `app.asar` handed to `extract` as the bundle is opened rather than hashed.
  Hashing the container files a real build under an identity nothing else will
  ever agree with; it did, and a recovered `1.20` was reported as an unknown
  build for it.
- A capture with no label now reaches the register. It used to write every
  artefact, its bundle and its pak, and leave no row saying they were there.
- A capture records the release its own data states, so the naming pass no
  longer reads it out of `generated/`, which is scratch.
- `false` in the version table reads back as nothing rather than as the truthy
  string `"False"`.
- Three builds recovered from Steam and captured complete: `1.20`, `1.20a` and
  `1.20b` of 25 August 2026. `1.20`'s bundle had been lost and is back.
