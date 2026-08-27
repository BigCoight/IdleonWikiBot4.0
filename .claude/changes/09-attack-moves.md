---
task: 09
bump: minor
format: false
---
- `ActiveTalentRepo` ported: **93 attack moves**, taking coverage to **130 of 159 (82%)**.
- **The section was never missing.** It was recorded as "`atkMoveMap` not extracted in 1.19" and treated as blocked; the data has been there all along under the name of the module that builds it. The bundle reads `nb.atkMoveMap = new l, nb.addAtkMoveDef("BLAH", {...})`, and `addAtkMoveDef` is one of the registering methods the extractor already shims -- so all 93 moves have been sitting in `scripts.CustomMaps` since the shim was written. No extractor change was needed.
- `CustomSourceRepo` is recorded as moved rather than outstanding: its data is `overrides/custom_sources.toml` and `SourceRepo` reads it. It declares no section and never did.
- The four fields nobody has worked out keep the game's own names -- `K`, `D`, `s`, `inputReq` -- as 3.0 kept them. The section is a mapping rather than rows, so the unnamed-column sweep cannot address them; they are named in the model's docstring instead.
