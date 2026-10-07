# Sprite sheets are cut by their own monster

- `Asset.monster` is the `MonsterRepo` key from `_sheet_animations()`, set only where `named_by` is `Sprite`. It is hidden from patch notes (a derivation, like `named_by`).
- A key absent from `MonsterRepo` falls back to the display-name rule: one holder cuts, several refuse. Refused sheets appear in the report's `unresolved` list as "shared by N monsters".
- `sheets()` takes an optional `archive`; with it, rows lacking `monster` are re-read from `rederive(..., rebuild=True)`. Without a bundle the name guard alone applies. `store/sprites.py` joins the modules allowed to re-derive (reached by the `sprites` command only).
- Measured on 1.22 (`49a106e5ea60`): six sheets have a shared name, not four: also `sprite-2-63` (Ghost, `ghost`) and `sprite-2-216` (Trench Fish, `w7b1`); both resolve to the monster they were already cut as.
