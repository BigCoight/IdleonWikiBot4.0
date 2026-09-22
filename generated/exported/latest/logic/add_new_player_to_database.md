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
t = Engine.engine
t.gameAttributes.DummyMap = new StringMap()
t = save.DummyMap
t.AttackLoadout = FirebaseStorage.deepCopyList(save.AttackLoadout)
t = save.DummyMap
t.EquipmentMap = FirebaseStorage.deepCopyList(save.EquipmentMap)
t = save.DummyMap
t.EquipmentOrder = FirebaseStorage.deepCopyList(save.EquipmentOrder)
t = save.DummyMap
t.EquipmentQuantity = FirebaseStorage.deepCopyList(save.EquipmentQuantity)
t = save.DummyMap
t.Exp0 = FirebaseStorage.deepCopyList(save.Exp0)
t = save.DummyMap
t.ExpReq0 = FirebaseStorage.deepCopyList(save.ExpReq0)
t = save.DummyMap
t.FoodCooldowns = FirebaseStorage.deepCopyList(save.FoodCooldowns)
t = save.DummyMap
t.InventoryOrder = FirebaseStorage.deepCopyList(save.InventoryOrder)
t = save.DummyMap
t.ItemMap = FirebaseStorage.deepCopyList(save.ItemMap)
t = save.DummyMap
t.ItemQuantity = FirebaseStorage.deepCopyList(save.ItemQuantity)
t = save.DummyMap
t.Lv0 = FirebaseStorage.deepCopyList(save.Lv0)
t = save.DummyMap
t.KillsLeft2Advance = FirebaseStorage.deepCopyList(save.KillsLeft2Advance)
t = save.DummyMap
t.ObolEquippedMap = FirebaseStorage.deepCopyList(save.ObolEquippedMap[0])
t = save.DummyMap
t.ObolEquippedOrder = FirebaseStorage.deepCopyList(save.ObolEquippedOrder[0])
t = save.DummyMap
t.OptionsList = FirebaseStorage.deepCopyList(save.OptionsList)
t = save.DummyMap
t.QuestHelperMenu = FirebaseStorage.deepCopyList(save.QuestHelperMenu)
t = save.DummyMap
t.SkillLevels = FirebaseStorage.deepCopyList(save.SkillLevels)
t = save.DummyMap
t.SkillLevelsMAX = FirebaseStorage.deepCopyList(save.SkillLevelsMAX)
t = save.DummyMap
t.MaxCarryCap = FirebaseStorage.deepCopyMap(save.MaxCarryCap)
t = save.DummyMap
t.QuestStatus = FirebaseStorage.deepCopyMap(save.QuestStatus)
t = save.DummyMap
t.QuestComplete = FirebaseStorage.deepCopyMap(save.QuestComplete)
t = save.DummyMap
t.NPCdialogue = FirebaseStorage.deepCopyMap(save.NPCdialogue)
t = save.DummyMap
t.CharacterClass = save.CharacterClass
t = save.DummyMap
t.CurrentMap = save.CurrentMap
t = save.DummyMap
t.FoodSlotsOwned = save.FoodSlotsOwned
t = save.DummyMap
t.Money = save.Money
t = save.DummyMap
t.AttackCooldowns = FirebaseStorage.deepCopyMap(save.AttackCooldowns)
t = save.DummyMap
t.RespawnTime = save.RespawnTime
t = save.DummyMap
t.PlayerHP = save.PlayerHP
t = save.DummyMap
t.PlayerMP = save.PlayerMP
t = save.DummyMap
t.AFKtarget = save.AFKtarget
t = save.DummyMap
t.PlayerAwayTime = save.TimeAway.Player
t = save.DummyMap
t.InventorySlotsOwned = save.InventorySlotsOwned
t = save.DummyMap
t.InvBagsUsed = FirebaseStorage.deepCopyMap(save.InvBagsUsed)
t = save.DummyMap
t.BuffsActive = FirebaseStorage.deepCopyList(save.BuffsActive)
t = save.DummyMap
t.PlayerAutoMoveTOGGLE = save.PlayerAutoMoveTOGGLE
t = save.DummyMap
t.StatueLevels = FirebaseStorage.deepCopyList(save.StatueLevels)
t = save.DummyMap
t.AnvilPA = FirebaseStorage.deepCopyList(save.AnvilPA)
t = save.DummyMap
t.AnvilPAstats = FirebaseStorage.deepCopyList(save.AnvilPAstats)
t = save.DummyMap
t.AnvilPAselect = FirebaseStorage.deepCopyList(save.AnvilPAselect)
t = save.DummyMap
t.PersonalValuesMap = FirebaseStorage.deepCopyMap(save.PersonalValuesMap)
t = save.DummyMap
t.PostOfficeInfo = FirebaseStorage.deepCopyList(save.PostOfficeInfo[3])
t = save.DummyMap
t.CardEquip = FirebaseStorage.deepCopyList(save.Cards[2])
t = save.DummyMap
t.CSetEq = FirebaseStorage.deepCopyMap(save.Cards[3])
t = save.DummyMap
t.Prayers = FirebaseStorage.deepCopyList(save.PrayersActive)
t = save.DummyMap
t.PlayerStuff = FirebaseStorage.deepCopyList(save.PlayerStuff)
t = save.DummyMap
t.PldTraps = FirebaseStorage.deepCopyList(save.PlacedTraps)
t = save.DummyMap
t.LockedSlots = FirebaseStorage.deepCopyList(save.LockedSlots)
cache.DNSM.SavePlDN = 1
t = save.DummyMap
t.TalPresetLISTS = FirebaseStorage.deepCopyList(save.TalPresetLISTS)
t = save.DummyMap
t.TalPresetATTACKS = FirebaseStorage.deepCopyList(save.TalPresetATTACKS)
t = save.DummyMap
t.CardPreset = FirebaseStorage.deepCopyList(save.CardPreset)
t = save.PlayerDATABASE
t[e] = save.DummyMap
return "txt"
```

**Reads:** `AFKtarget`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `AttackCooldowns`, `AttackLoadout`, `BuffsActive`, `CardPreset`, `Cards`, `CharacterClass`, `CurrentMap`, `DNSM`, `DummyMap`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `FoodCooldowns`, `FoodSlotsOwned`, `InvBagsUsed`, `InventoryOrder`, `InventorySlotsOwned`, `ItemMap`, `ItemQuantity`, `KillsLeft2Advance`, `LockedSlots`, `Lv0`, `MaxCarryCap`, `Money`, `NPCdialogue`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsList`, `PersonalValuesMap`, `PlacedTraps`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `PlayerHP`, `PlayerMP`, `PlayerStuff`, `PostOfficeInfo`, `PrayersActive`, `QuestComplete`, `QuestHelperMenu`, `QuestStatus`, `RespawnTime`, `SkillLevels`, `SkillLevelsMAX`, `StatueLevels`, `TalPresetATTACKS`, `TalPresetLISTS`, `TimeAway`  
