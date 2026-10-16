# LoadPlayerInfo

1.22 → 1.23. *1 changed.*

### `LoadPlayerInfo`

- **Retuned** `t = Engine.engine t.gameAttributes.DummyMap  ->  save.DummyMap`
- **Retuned** `t = Engine.engine t.gameAttributes.AttackLoadout  ->  save.AttackLoadout`
- **Retuned** `t = Engine.engine t.gameAttributes.EquipmentMap  ->  save.EquipmentMap`
- **Retuned** `t = Engine.engine t.gameAttributes.EquipmentOrder  ->  save.EquipmentOrder`
- **Retuned** `t = Engine.engine t.gameAttributes.EquipmentQuantity  ->  save.EquipmentQuantity`
- **Retuned** `t = Engine.engine t.gameAttributes.Exp0  ->  save.Exp0`
- **Retuned** `t = Engine.engine t.gameAttributes.ExpReq0  ->  save.ExpReq0`
- **Retuned** `t = Engine.engine t.gameAttributes.FoodCooldowns  ->  save.FoodCooldowns`
- **Retuned** `t = Engine.engine t.gameAttributes.InventoryOrder  ->  save.InventoryOrder`
- **Retuned** `t = Engine.engine t.gameAttributes.ItemMap  ->  save.ItemMap`
- **Retuned** `t = Engine.engine t.gameAttributes.ItemQuantity  ->  save.ItemQuantity`
- **Retuned** `t = Engine.engine t.gameAttributes.Lv0  ->  save.Lv0`
- **Retuned** `t = Engine.engine t.gameAttributes.KillsLeft2Advance  ->  save.KillsLeft2Advance`
- **Retuned** `t = Engine.engine t.gameAttributes.OptionsList  ->  save.OptionsList`
- **Retuned** `t = Engine.engine t.gameAttributes.QuestHelperMenu  ->  save.QuestHelperMenu`
- **Retuned** `t = Engine.engine t.gameAttributes.SkillLevels  ->  save.SkillLevels`
- **Retuned** `t = Engine.engine t.gameAttributes.SkillLevelsMAX  ->  save.SkillLevelsMAX`
- **Retuned** `t = Engine.engine t.gameAttributes.MaxCarryCap  ->  save.MaxCarryCap`
- **Retuned** `t = Engine.engine t.gameAttributes.QuestStatus  ->  save.QuestStatus`
- **Retuned** `t = Engine.engine t.gameAttributes.QuestComplete  ->  save.QuestComplete`
- **Retuned** `t = Engine.engine t.gameAttributes.NPCdialogue  ->  save.NPCdialogue`
- **Retuned** `t = Engine.engine t.gameAttributes.CharacterClass  ->  save.CharacterClass`
- **Retuned** `t = Engine.engine t.gameAttributes.CurrentMap  ->  save.CurrentMap`
- **Retuned** `t = Engine.engine t.gameAttributes.FoodSlotsOwned  ->  save.FoodSlotsOwned`
- **Retuned** `t = Engine.engine t.gameAttributes.Money  ->  save.Money`
- **Retuned** `t = Engine.engine t.gameAttributes.AttackCooldowns  ->  save.AttackCooldowns`
- **Retuned** `t = Engine.engine t.gameAttributes.RespawnTime  ->  save.RespawnTime, in 2 places`
- **Retuned** `t = Engine.engine t.gameAttributes.PlayerHP  ->  save.PlayerHP`
- **Retuned** `t = Engine.engine t.gameAttributes.PlayerMP  ->  save.PlayerMP, in 2 places`
- **Retuned** `Engine.engine.gameAttributes.PlayerMP  ->  save.PlayerMP, in 2 places`
- **Retuned** `t = Engine.engine t.gameAttributes.AFKtarget  ->  save.AFKtarget`
- **Retuned** `t = Engine.engine t.gameAttributes.InventorySlotsOwned  ->  save.InventorySlotsOwned`
- **Retuned** `t = Engine.engine t.gameAttributes.InvBagsUsed  ->  save.InvBagsUsed`
- **Retuned** `t = Engine.engine t.gameAttributes.BuffsActive  ->  save.BuffsActive`
- **Retuned** `t = Engine.engine t.gameAttributes.PlayerAutoMoveTOGGLE  ->  save.PlayerAutoMoveTOGGLE`
- **Retuned** `t = Engine.engine t.gameAttributes.StatueLevels  ->  save.StatueLevels`
- **Retuned** `t = Engine.engine t.gameAttributes.AnvilPA  ->  save.AnvilPA`
- **Retuned** `t = Engine.engine t.gameAttributes.AnvilPAstats  ->  save.AnvilPAstats`
- **Retuned** `t = Engine.engine t.gameAttributes.AnvilPAselect  ->  save.AnvilPAselect`
- **Retuned** `t = Engine.engine t.gameAttributes.PersonalValuesMap  ->  save.PersonalValuesMap`
- **Retuned** `t = save.TimeAway t.Player  ->  save.TimeAway.Player`
- **Retuned** `t = Engine.engine t.gameAttributes.PrayersActive  ->  save.PrayersActive`
- **Retuned** `t = Engine.engine t.gameAttributes.PlayerStuff  ->  save.PlayerStuff`
- **Retuned** `t = Engine.engine t.gameAttributes.PlacedTraps  ->  save.PlacedTraps`
- **Retuned** `t = Engine.engine t.gameAttributes.LockedSlots  ->  save.LockedSlots`
- **Retuned** `t = Engine.engine t.gameAttributes.TalPresetLISTS  ->  save.TalPresetLISTS`
- **Retuned** `t = Engine.engine t.gameAttributes.TalPresetATTACKS  ->  save.TalPresetATTACKS`
- **Retuned** `t = Engine.engine t.gameAttributes.CardPreset  ->  save.CardPreset`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyMap</i> = save.PlayerDATABASE[e]
<i>save.AttackLoadout</i> = save.DummyMap.AttackLoadout
<i>save.EquipmentMap</i> = save.DummyMap.EquipmentMap
<i>save.EquipmentOrder</i> = save.DummyMap.EquipmentOrder
<i>save.EquipmentQuantity</i> = save.DummyMap.EquipmentQuantity
<i>save.Exp0</i> = save.DummyMap.Exp0
<i>save.ExpReq0</i> = save.DummyMap.ExpReq0
<i>save.FoodCooldowns</i> = save.DummyMap.FoodCooldowns
<i>save.InventoryOrder</i> = save.DummyMap.InventoryOrder
<i>save.ItemMap</i> = save.DummyMap.ItemMap
<i>save.ItemQuantity</i> = save.DummyMap.ItemQuantity
<i>save.Lv0</i> = save.DummyMap.Lv0
<i>save.KillsLeft2Advance</i> = save.DummyMap.KillsLeft2Advance
save.ObolEquippedOrder[0] = save.DummyMap.ObolEquippedOrder
save.ObolEquippedMap[0] = save.DummyMap.ObolEquippedMap
<i>save.OptionsList</i> = save.DummyMap.OptionsList
if not (null != save.OptionsList[11]
    and save.OptionsList[11] != 0):
    save.OptionsList[11] = []
… 6 unchanged lines
    save.OptionsList[13].push(1)
    save.OptionsList[13].push(&quot;Scripticus2&quot;)
    save.OptionsList[13].push(0)
<i>save.QuestHelperMenu</i> = save.DummyMap.QuestHelperMenu
<i>save.SkillLevels</i> = save.DummyMap.SkillLevels
<i>save.SkillLevelsMAX</i> = save.DummyMap.SkillLevelsMAX
<i>save.MaxCarryCap</i> = save.DummyMap.MaxCarryCap
<i>save.QuestStatus</i> = save.DummyMap.QuestStatus
<i>save.QuestComplete</i> = save.DummyMap.QuestComplete
<i>save.NPCdialogue</i> = save.DummyMap.NPCdialogue
<i>save.CharacterClass</i> = save.DummyMap.CharacterClass
<i>save.CurrentMap</i> = save.DummyMap.CurrentMap
<i>save.FoodSlotsOwned</i> = save.DummyMap.FoodSlotsOwned
<i>save.Money</i> = save.DummyMap.Money
<i>save.AttackCooldowns</i> = save.DummyMap.AttackCooldowns
<i>save.RespawnTime</i> = save.DummyMap.RespawnTime
<i>save.PlayerHP</i> = save.DummyMap.PlayerHP
<i>save.PlayerMP</i> = save.DummyMap.PlayerMP
if save.PlayerMP &lt; 0:
    <i>save.PlayerMP</i> = 5
<i>save.AFKtarget</i> = str(save.DummyMap.AFKtarget)
<i>save.RespawnTime</i> = save.DummyMap.RespawnTime
<i>save.InventorySlotsOwned</i> = save.DummyMap.InventorySlotsOwned
<i>save.InvBagsUsed</i> = save.DummyMap.InvBagsUsed
<i>save.BuffsActive</i> = save.DummyMap.BuffsActive
<i>save.PlayerAutoMoveTOGGLE</i> = save.DummyMap.PlayerAutoMoveTOGGLE
<i>save.StatueLevels</i> = save.DummyMap.StatueLevels
<i>save.AnvilPA</i> = save.DummyMap.AnvilPA
<i>save.AnvilPAstats</i> = save.DummyMap.AnvilPAstats
<i>save.AnvilPAselect</i> = save.DummyMap.AnvilPAselect
<i>save.PersonalValuesMap</i> = save.DummyMap.PersonalValuesMap
<i>save.TimeAway.Player</i> = save.DummyMap.PlayerAwayTime
save.PostOfficeInfo[3] = save.DummyMap.PostOfficeInfo
save.Cards[2] = save.DummyMap.CardEquip
save.Cards[3] = save.DummyMap.CSetEq
<i>save.PrayersActive</i> = save.DummyMap.Prayers
<i>save.PlayerStuff</i> = save.DummyMap.PlayerStuff
<i>save.PlacedTraps</i> = save.DummyMap.PldTraps
<i>save.LockedSlots</i> = save.DummyMap.LockedSlots
<i>save.TalPresetLISTS</i> = save.DummyMap.TalPresetLISTS
<i>save.TalPresetATTACKS</i> = save.DummyMap.TalPresetATTACKS
<i>save.CardPreset</i> = save.DummyMap.CardPreset
return &quot;txt&quot;
</pre>

</details>
