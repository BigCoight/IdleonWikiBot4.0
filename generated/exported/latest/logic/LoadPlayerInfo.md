# LoadPlayerInfo

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [LoadPlayerInfo](#loadplayerinfo)

---

### LoadPlayerInfo

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
save.DummyMap = save.PlayerDATABASE[e]
save.AttackLoadout = save.DummyMap.AttackLoadout
save.EquipmentMap = save.DummyMap.EquipmentMap
save.EquipmentOrder = save.DummyMap.EquipmentOrder
save.EquipmentQuantity = save.DummyMap.EquipmentQuantity
save.Exp0 = save.DummyMap.Exp0
save.ExpReq0 = save.DummyMap.ExpReq0
save.FoodCooldowns = save.DummyMap.FoodCooldowns
save.InventoryOrder = save.DummyMap.InventoryOrder
save.ItemMap = save.DummyMap.ItemMap
save.ItemQuantity = save.DummyMap.ItemQuantity
save.Lv0 = save.DummyMap.Lv0
save.KillsLeft2Advance = save.DummyMap.KillsLeft2Advance
save.ObolEquippedOrder[0] = save.DummyMap.ObolEquippedOrder
save.ObolEquippedMap[0] = save.DummyMap.ObolEquippedMap
save.OptionsList = save.DummyMap.OptionsList
if not (null != save.OptionsList[11] and save.OptionsList[11] != 0):
    save.OptionsList[11] = []
    save.OptionsList[11].push(710)
    save.OptionsList[11].push(10)
if not (null != save.OptionsList[13] and save.OptionsList[13] != 0):
    save.OptionsList[13] = []
    save.OptionsList[13].push(1)
    save.OptionsList[13].push(1)
    save.OptionsList[13].push("Scripticus2")
    save.OptionsList[13].push(0)
save.QuestHelperMenu = save.DummyMap.QuestHelperMenu
save.SkillLevels = save.DummyMap.SkillLevels
save.SkillLevelsMAX = save.DummyMap.SkillLevelsMAX
save.MaxCarryCap = save.DummyMap.MaxCarryCap
save.QuestStatus = save.DummyMap.QuestStatus
save.QuestComplete = save.DummyMap.QuestComplete
save.NPCdialogue = save.DummyMap.NPCdialogue
save.CharacterClass = save.DummyMap.CharacterClass
save.CurrentMap = save.DummyMap.CurrentMap
save.FoodSlotsOwned = save.DummyMap.FoodSlotsOwned
save.Money = save.DummyMap.Money
save.AttackCooldowns = save.DummyMap.AttackCooldowns
save.RespawnTime = save.DummyMap.RespawnTime
save.PlayerHP = save.DummyMap.PlayerHP
save.PlayerMP = save.DummyMap.PlayerMP
if save.PlayerMP < 0:
    save.PlayerMP = 5
save.AFKtarget = str(save.DummyMap.AFKtarget)
save.RespawnTime = save.DummyMap.RespawnTime
save.InventorySlotsOwned = save.DummyMap.InventorySlotsOwned
save.InvBagsUsed = save.DummyMap.InvBagsUsed
save.BuffsActive = save.DummyMap.BuffsActive
save.PlayerAutoMoveTOGGLE = save.DummyMap.PlayerAutoMoveTOGGLE
save.StatueLevels = save.DummyMap.StatueLevels
save.AnvilPA = save.DummyMap.AnvilPA
save.AnvilPAstats = save.DummyMap.AnvilPAstats
save.AnvilPAselect = save.DummyMap.AnvilPAselect
save.PersonalValuesMap = save.DummyMap.PersonalValuesMap
save.TimeAway.Player = save.DummyMap.PlayerAwayTime
save.PostOfficeInfo[3] = save.DummyMap.PostOfficeInfo
save.Cards[2] = save.DummyMap.CardEquip
save.Cards[3] = save.DummyMap.CSetEq
save.PrayersActive = save.DummyMap.Prayers
save.PlayerStuff = save.DummyMap.PlayerStuff
save.PlacedTraps = save.DummyMap.PldTraps
save.LockedSlots = save.DummyMap.LockedSlots
save.TalPresetLISTS = save.DummyMap.TalPresetLISTS
save.TalPresetATTACKS = save.DummyMap.TalPresetATTACKS
save.CardPreset = save.DummyMap.CardPreset
return "txt"
```

**Uses:** `push`  
**Reads:** `AFKtarget`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `AttackCooldowns`, `AttackLoadout`, `BuffsActive`, `CardPreset`, `Cards`, `CharacterClass`, `CurrentMap`, `DummyMap`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `FoodCooldowns`, `FoodSlotsOwned`, `InvBagsUsed`, `InventoryOrder`, `InventorySlotsOwned`, `ItemMap`, `ItemQuantity`, `KillsLeft2Advance`, `LockedSlots`, `Lv0`, `MaxCarryCap`, `Money`, `NPCdialogue`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsList`, `PersonalValuesMap`, `PlacedTraps`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `PlayerHP`, `PlayerMP`, `PlayerStuff`, `PostOfficeInfo`, `PrayersActive`, `QuestComplete`, `QuestHelperMenu`, `QuestStatus`, `RespawnTime`, `SkillLevels`, `SkillLevelsMAX`, `StatueLevels`, `TalPresetATTACKS`, `TalPresetLISTS`, `TimeAway`  
