# Hitscanning

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Hitscanning](#hitscanning)

---

### Hitscanning

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t` (read, then reused as a counter), `i` (read, then reused as a counter), `s`

```python
if save.MonsterAlive[floor(e + 1)] == 1
    and DistanceEqn(t, i, save.MapMonstersList[floor(e)].getXCenter(), save.MapMonstersList[floor(e)].getYCenter()) < s
    and save.MonsterHP[floor(save.MapMonstersList[floor(e)].ActorEvents_1._MonsterID)] > 0:
    if save.MapMonstersList[floor(e)].ActorEvents_1._PetStatus == 0:
        t = save.MonsterDefinitionsGET
        t = "Monster" == t[save.MapMonstersList[floor(e)].ActorEvents_1._MonsterType].Type
    else:
        t = false
    return if t
        then if save.CurrentMap == 216
        and save.MapMonstersList[floor(e)].getYCenter() > 950 then 0 else 1 else 0
else:
    return 0
```

**Uses:** `DistanceEqn`, `getXCenter`, `getYCenter`  
**Reads:** `CurrentMap`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`  
