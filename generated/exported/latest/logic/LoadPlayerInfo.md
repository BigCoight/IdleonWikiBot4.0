# LoadPlayerInfo

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [LoadPlayerInfo](#loadplayerinfo)

---

### LoadPlayerInfo

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
t = Engine.engine
t.gameAttributes.DummyMap = save.PlayerDATABASE[e]
t = Engine.engine
t.gameAttributes.AttackLoadout = save.DummyMap.AttackLoadout
t = Engine.engine
t.gameAttributes.EquipmentMap = save.DummyMap.EquipmentMap
t = Engine.engine
t.gameAttributes.EquipmentOrder = save.DummyMap.EquipmentOrder
t = Engine.engine
t.gameAttributes.EquipmentQuantity = save.DummyMap.EquipmentQuantity
t = Engine.engine
t.gameAttributes.Exp0 = save.DummyMap.Exp0
t = Engine.engine
t.gameAttributes.ExpReq0 = save.DummyMap.ExpReq0
t = Engine.engine
t.gameAttributes.FoodCooldowns = save.DummyMap.FoodCooldowns
t = Engine.engine
t.gameAttributes.InventoryOrder = save.DummyMap.InventoryOrder
t = Engine.engine
t.gameAttributes.ItemMap = save.DummyMap.ItemMap
t = Engine.engine
t.gameAttributes.ItemQuantity = save.DummyMap.ItemQuantity
t = Engine.engine
t.gameAttributes.Lv0 = save.DummyMap.Lv0
t = Engine.engine
t.gameAttributes.KillsLeft2Advance = save.DummyMap.KillsLeft2Advance
save.ObolEquippedOrder[0] = save.DummyMap.ObolEquippedOrder
save.ObolEquippedMap[0] = save.DummyMap.ObolEquippedMap
t = Engine.engine
t.gameAttributes.OptionsList = save.DummyMap.OptionsList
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
t = Engine.engine
t.gameAttributes.QuestHelperMenu = save.DummyMap.QuestHelperMenu
t = Engine.engine
t.gameAttributes.SkillLevels = save.DummyMap.SkillLevels
t = Engine.engine
t.gameAttributes.SkillLevelsMAX = save.DummyMap.SkillLevelsMAX
t = Engine.engine
t.gameAttributes.MaxCarryCap = save.DummyMap.MaxCarryCap
t = Engine.engine
t.gameAttributes.QuestStatus = save.DummyMap.QuestStatus
t = Engine.engine
t.gameAttributes.QuestComplete = save.DummyMap.QuestComplete
t = Engine.engine
t.gameAttributes.NPCdialogue = save.DummyMap.NPCdialogue
t = Engine.engine
t.gameAttributes.CharacterClass = save.DummyMap.CharacterClass
t = Engine.engine
t.gameAttributes.CurrentMap = save.DummyMap.CurrentMap
t = Engine.engine
t.gameAttributes.FoodSlotsOwned = save.DummyMap.FoodSlotsOwned
t = Engine.engine
t.gameAttributes.Money = save.DummyMap.Money
t = Engine.engine
t.gameAttributes.AttackCooldowns = save.DummyMap.AttackCooldowns
t = Engine.engine
t.gameAttributes.RespawnTime = save.DummyMap.RespawnTime
t = Engine.engine
t.gameAttributes.PlayerHP = save.DummyMap.PlayerHP
t = Engine.engine
t.gameAttributes.PlayerMP = save.DummyMap.PlayerMP
if save.PlayerMP < 0:
    Engine.engine.gameAttributes.PlayerMP = 5
t = Engine.engine
t.gameAttributes.AFKtarget = str(save.DummyMap.AFKtarget)
t = Engine.engine
t.gameAttributes.RespawnTime = save.DummyMap.RespawnTime
t = Engine.engine
t.gameAttributes.InventorySlotsOwned = save.DummyMap.InventorySlotsOwned
t = Engine.engine
t.gameAttributes.InvBagsUsed = save.DummyMap.InvBagsUsed
t = Engine.engine
t.gameAttributes.BuffsActive = save.DummyMap.BuffsActive
t = Engine.engine
t.gameAttributes.PlayerAutoMoveTOGGLE = save.DummyMap.PlayerAutoMoveTOGGLE
t = Engine.engine
t.gameAttributes.StatueLevels = save.DummyMap.StatueLevels
t = Engine.engine
t.gameAttributes.AnvilPA = save.DummyMap.AnvilPA
t = Engine.engine
t.gameAttributes.AnvilPAstats = save.DummyMap.AnvilPAstats
t = Engine.engine
t.gameAttributes.AnvilPAselect = save.DummyMap.AnvilPAselect
t = Engine.engine
t.gameAttributes.PersonalValuesMap = save.DummyMap.PersonalValuesMap
t = save.TimeAway
t.Player = save.DummyMap.PlayerAwayTime
save.PostOfficeInfo[3] = save.DummyMap.PostOfficeInfo
save.Cards[2] = save.DummyMap.CardEquip
save.Cards[3] = save.DummyMap.CSetEq
t = Engine.engine
t.gameAttributes.PrayersActive = save.DummyMap.Prayers
t = Engine.engine
t.gameAttributes.PlayerStuff = save.DummyMap.PlayerStuff
t = Engine.engine
t.gameAttributes.PlacedTraps = save.DummyMap.PldTraps
t = Engine.engine
t.gameAttributes.LockedSlots = save.DummyMap.LockedSlots
t = Engine.engine
t.gameAttributes.TalPresetLISTS = save.DummyMap.TalPresetLISTS
t = Engine.engine
t.gameAttributes.TalPresetATTACKS = save.DummyMap.TalPresetATTACKS
t = Engine.engine
t.gameAttributes.CardPreset = save.DummyMap.CardPreset
return "txt"
```

**Uses:** `push`  
**Reads:** `Cards`, `DummyMap`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsList`, `PlayerDATABASE`, `PlayerMP`, `PostOfficeInfo`, `TimeAway`  
