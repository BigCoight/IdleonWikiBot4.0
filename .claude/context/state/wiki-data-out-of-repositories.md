# Wiki data out of the repository layer (Task 16)

Measured on 1.22 with the whole export run by `main` (93bb9254) and by this branch, 698 files each, read from `generated/sections` and `archive` of the main checkout.

## Export difference

Only `Item/ItemRepo.json` and `Item/SpecificItemRepo.json` change, in both `repo/` and `list/`, on 30 keychains (EquipmentKeychain0 to 29). `Enemies/MonsterDropRepo.json` and every other file are equal.

| Key | Change |
|---|---|
| `misc2` | 30 rows: `[[Keychains#Misc 2 Rolling\|Misc 2 Table]]` becomes `""`; EquipmentKeychain29 becomes `5% Damage Multi` |
| `misc1` | 1 row: EquipmentKeychain29 `""` becomes `30% Money` |
| `secondBonusRolled` | new boolean on the 30; true on EquipmentKeychain0 to 24, false on 25 to 29 |

No `[[` or `{{` remains in any string under `repo/`.

## What the wiki side loses

Each output that read `misc2` of a keychain no longer receives the link: `core/wiki/item.py:93` (`("misc2", item.misc_2)`) and `core/wiki/subjects/item.py:57` (`misc2` in the item data page), so the item data JSON, `Template:ItemDataStore` (`Misc2`) and the item infobox and tables on 30 keychain pages. The wiki subject adds `[[Keychains#Misc 2 Rolling|Misc 2 Table]]` where `second_bonus_rolled` is true. EquipmentKeychain29 now carries `misc1` `30% Money` and `misc2` `5% Damage Multi` from its `UQ` fields.
