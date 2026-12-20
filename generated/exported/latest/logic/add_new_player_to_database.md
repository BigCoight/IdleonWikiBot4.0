# add_new_player_to_database

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [add_new_player_to_database](#add_new_player_to_database)

---

### add_new_player_to_database

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
save.DummyMap = new StringMap()
i = save.DummyMap
i.AttackLoadout = FirebaseStorage.deepCopyList(save.AttackLoadout)
i = save.DummyMap
i.EquipmentMap = FirebaseStorage.deepCopyList(save.EquipmentMap)
i = save.DummyMap
i.EquipmentOrder = FirebaseStorage.deepCopyList(save.EquipmentOrder)
i = save.DummyMap
i.EquipmentQuantity = FirebaseStorage.deepCopyList(save.EquipmentQuantity)
i = save.DummyMap
i.Exp0 = FirebaseStorage.deepCopyList(save.Exp0)
i = save.DummyMap
i.ExpReq0 = FirebaseStorage.deepCopyList(save.ExpReq0)
i = save.DummyMap
i.FoodCooldowns = FirebaseStorage.deepCopyList(save.FoodCooldowns)
i = save.DummyMap
i.InventoryOrder = FirebaseStorage.deepCopyList(save.InventoryOrder)
i = save.DummyMap
i.ItemMap = FirebaseStorage.deepCopyList(save.ItemMap)
i = save.DummyMap
i.ItemQuantity = FirebaseStorage.deepCopyList(save.ItemQuantity)
i = save.DummyMap
i.Lv0 = FirebaseStorage.deepCopyList(save.Lv0)
i = save.DummyMap
i.KillsLeft2Advance = FirebaseStorage.deepCopyList(save.KillsLeft2Advance)
i = save.DummyMap
i.ObolEquippedMap = FirebaseStorage.deepCopyList(save.ObolEquippedMap[0])
i = save.DummyMap
i.ObolEquippedOrder = FirebaseStorage.deepCopyList(save.ObolEquippedOrder[0])
i = save.DummyMap
i.OptionsList = FirebaseStorage.deepCopyList(save.OptionsList)
i = save.DummyMap
i.QuestHelperMenu = FirebaseStorage.deepCopyList(save.QuestHelperMenu)
i = save.DummyMap
i.SkillLevels = FirebaseStorage.deepCopyList(save.SkillLevels)
i = save.DummyMap
i.SkillLevelsMAX = FirebaseStorage.deepCopyList(save.SkillLevelsMAX)
i = save.DummyMap
i.MaxCarryCap = FirebaseStorage.deepCopyMap(save.MaxCarryCap)
i = save.DummyMap
i.QuestStatus = FirebaseStorage.deepCopyMap(save.QuestStatus)
i = save.DummyMap
i.QuestComplete = FirebaseStorage.deepCopyMap(save.QuestComplete)
i = save.DummyMap
i.NPCdialogue = FirebaseStorage.deepCopyMap(save.NPCdialogue)
i = save.DummyMap
i.CharacterClass = save.CharacterClass
i = save.DummyMap
i.CurrentMap = save.CurrentMap
i = save.DummyMap
i.FoodSlotsOwned = save.FoodSlotsOwned
i = save.DummyMap
i.Money = save.Money
i = save.DummyMap
i.AttackCooldowns = FirebaseStorage.deepCopyMap(save.AttackCooldowns)
i = save.DummyMap
i.RespawnTime = save.RespawnTime
i = save.DummyMap
i.PlayerHP = save.PlayerHP
i = save.DummyMap
i.PlayerMP = save.PlayerMP
i = save.DummyMap
i.AFKtarget = save.AFKtarget
i = save.DummyMap
i.PlayerAwayTime = save.TimeAway.Player
i = save.DummyMap
i.InventorySlotsOwned = save.InventorySlotsOwned
i = save.DummyMap
i.InvBagsUsed = FirebaseStorage.deepCopyMap(save.InvBagsUsed)
i = save.DummyMap
i.BuffsActive = FirebaseStorage.deepCopyList(save.BuffsActive)
i = save.DummyMap
i.PlayerAutoMoveTOGGLE = save.PlayerAutoMoveTOGGLE
i = save.DummyMap
i.StatueLevels = FirebaseStorage.deepCopyList(save.StatueLevels)
i = save.DummyMap
i.AnvilPA = FirebaseStorage.deepCopyList(save.AnvilPA)
i = save.DummyMap
i.AnvilPAstats = FirebaseStorage.deepCopyList(save.AnvilPAstats)
i = save.DummyMap
i.AnvilPAselect = FirebaseStorage.deepCopyList(save.AnvilPAselect)
i = save.DummyMap
i.PersonalValuesMap = FirebaseStorage.deepCopyMap(save.PersonalValuesMap)
i = save.DummyMap
i.PostOfficeInfo = FirebaseStorage.deepCopyList(save.PostOfficeInfo[3])
i = save.DummyMap
i.CardEquip = FirebaseStorage.deepCopyList(save.Cards[2])
i = save.DummyMap
i.CSetEq = FirebaseStorage.deepCopyMap(save.Cards[3])
i = save.DummyMap
i.Prayers = FirebaseStorage.deepCopyList(save.PrayersActive)
i = save.DummyMap
i.PlayerStuff = FirebaseStorage.deepCopyList(save.PlayerStuff)
i = save.DummyMap
i.PldTraps = FirebaseStorage.deepCopyList(save.PlacedTraps)
i = save.DummyMap
i.LockedSlots = FirebaseStorage.deepCopyList(save.LockedSlots)
cache.DNSM.SavePlDN = 1
i = save.DummyMap
i.TalPresetLISTS = FirebaseStorage.deepCopyList(save.TalPresetLISTS)
i = save.DummyMap
i.TalPresetATTACKS = FirebaseStorage.deepCopyList(save.TalPresetATTACKS)
i = save.DummyMap
i.CardPreset = FirebaseStorage.deepCopyList(save.CardPreset)
i = save.PlayerDATABASE
i[e] = save.DummyMap
return "txt"
```

**Reads:** `AFKtarget`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `AttackCooldowns`, `AttackLoadout`, `BuffsActive`, `CardPreset`, `Cards`, `CharacterClass`, `CurrentMap`, `DNSM`, `DummyMap`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `FoodCooldowns`, `FoodSlotsOwned`, `InvBagsUsed`, `InventoryOrder`, `InventorySlotsOwned`, `ItemMap`, `ItemQuantity`, `KillsLeft2Advance`, `LockedSlots`, `Lv0`, `MaxCarryCap`, `Money`, `NPCdialogue`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsList`, `PersonalValuesMap`, `PlacedTraps`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `PlayerHP`, `PlayerMP`, `PlayerStuff`, `PostOfficeInfo`, `PrayersActive`, `QuestComplete`, `QuestHelperMenu`, `QuestStatus`, `RespawnTime`, `SkillLevels`, `SkillLevelsMAX`, `StatueLevels`, `TalPresetATTACKS`, `TalPresetLISTS`, `TimeAway`  
