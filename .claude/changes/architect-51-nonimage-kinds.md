---
task: architect
bump: patch
format: false
---
- Each non-image kind already has an answer this project holds and is not using.
- **A font has a picture.** Every changed `.fnt` has a `.png` beside it, and the
  two do not always move together: on 1.20b → 1.20c `font-101` and `font-107`
  had their **glyphs redrawn**, while `font-106`, `font-109` and `font-259` only
  **moved their spacing**. Two different patch facts, both currently rendered as
  a broken image slot.
- **A scene has a name, already parsed.** `_scenes.json` holds 161 `id → name`
  entries: `scene-3.mbs` is **`GrasslandaTown`** and `scene-78.mbs` is
  **`xSpaceaaTown`**. The changelog prints the filename while the project holds
  the name — decision 167's `TalentRepo` printing `**225**` over a row that said
  `Castle Convene` underneath.
