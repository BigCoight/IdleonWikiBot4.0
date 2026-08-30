# KilledMonsterType

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [branch](#branch)

---

### branch

```python
if save.QuestComplete.Sprout2 == 0:
    Engine.engine.gameAttributes.DummyNumber = 0
    for index in range(8):
        if "Blank" != save.EquipmentOrder[0][index] and index != 1:
            Engine.engine.gameAttributes.DummyNumber = 1
    if save.DummyNumber == 0:
        save.QuestStatus.Sprout2[0] += 1
```

**Reads:** `DummyNumber`, `EquipmentOrder`, `QuestComplete`, `QuestStatus`  
