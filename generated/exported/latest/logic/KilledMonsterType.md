# KilledMonsterType

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [branch](#branch)

---

### branch

```
if (save.QuestComplete.Sprout2 == 0):
    Engine.engine.gameAttributes.DummyNumber = 0
    for s in range(8):
        if "Blank" != save.EquipmentOrder[0][s] and s != 1:
            Engine.engine.gameAttributes.DummyNumber = 1
    if save.DummyNumber == 0:
        save.QuestStatus.Sprout2[0] += 1
```

**Reads:** `DummyNumber`, `EquipmentOrder`, `QuestComplete`, `QuestStatus`  
