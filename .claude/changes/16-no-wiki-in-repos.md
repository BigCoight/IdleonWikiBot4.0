---
task: 16
bump: minor
format: true
renderer: false
---
- **A keychain publishes what the game says.** `misc2` is no longer the wiki link on all 30 keychains. A rolled keychain (0 to 24) has an empty `misc2` and `secondBonusRolled: true`; EquipmentKeychain29 exports `30% Money` and `5% Damage Multi` from its `UQ` fields. Keychains 25 to 28 have empty bonuses; the question is on the developer list.
- **No wiki data in `repos/` or `models/`.** `Drop` and `MonsterDropRepo` write numbers through `models/numbers.positional`, not `core.wiki.values`. `tests/test_repository_layer_holds_no_wiki.py` fails on a `core.wiki` import under `repos/` or `models/`, and on `[[` or `{{` in the 1.22 export.

**Measured.** Full export of 1.22 by `main` and by this branch: 698 files each; only `ItemRepo.json` and `SpecificItemRepo.json` differ (`repo/` and `list/`): `misc2` on 30 keychains, `misc1` on 1, and the new key `secondBonusRolled` on 30. `MonsterDropRepo.json` is equal. Details in `context/state/wiki-data-out-of-repositories.md`.
