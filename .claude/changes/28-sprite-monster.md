---
task: 28-sprite-monster
bump: minor
format: true
renderer: false
---
- `AssetRepo` rows named by `Sprite` carry `monster`, the key of the animation the sheet holds (225 of 225 on 1.22); `None` elsewhere.
- `sprites` cuts a sheet by that key. Without it, a display name shared by several monsters refuses the sheet with the reason instead of taking the first match.
- A capture whose rows predate `monster` is read from its re-derivation (`rebuild=True`); the archived `data.json` is not edited.
