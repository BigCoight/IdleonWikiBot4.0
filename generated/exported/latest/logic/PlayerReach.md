# PlayerReach

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PlayerReach](#playerreach)

---

### PlayerReach

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
e = save.OtherPlayers
t = str(save.UserInfo[0])
if null != e[t].ActorEvents_20._TargetEnemy:
    e = save.MonsterDefinitionsGET
    t = str(save.UserInfo[0])
    t = save.OtherPlayers[t].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType
    if "Monster" == e[t].Type:
        e = save.ItemDefinitionsGET
        if "Null" != e[str(save.EquipmentOrder[0][1])].Reach:
            if Windwalker("CompassTempest", 0, 0) == 1:
                e = save.ItemDefinitionsGET
                return e[str(save.EquipmentOrder[0][1])].Reach
                  + Windwalker("Compass_Range", 0, 0)
            else:
                e = save.ItemDefinitionsGET
                return e[str(save.EquipmentOrder[0][1])].Reach + GetBuffBonuses(288, 1)
        else:
            return 200 + GetBuffBonuses(288, 1)
    else:
        e = save.MonsterDefinitionsGET
        t = str(save.UserInfo[0])
        t = save.OtherPlayers[t].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType
        if "Ore" == e[t].Type:
            return 65
        else:
            e = save.MonsterDefinitionsGET
            t = str(save.UserInfo[0])
            t = save.OtherPlayers[t].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType
            if "Tree" == e[t].Type:
                return 46
            else:
                e = save.MonsterDefinitionsGET
                t = str(save.UserInfo[0])
                return if "Bug" == e[save.OtherPlayers[t].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType].Type then 50 else 70
return 70
```

**Uses:** `GetBuffBonuses`, `Windwalker`  
**Reads:** `EquipmentOrder`, `ItemDefinitionsGET`, `MonsterDefinitionsGET`, `OtherPlayers`, `UserInfo`  
