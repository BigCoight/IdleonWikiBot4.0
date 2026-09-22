# ItemUsed

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DungCredits1](#dungcredits1)
- [DungCredits2](#dungcredits2)
- [XP](#xp)

---

### DungCredits1

**Inputs:** `t`

```python
save.OptionsListAccount[71] = round(save.OptionsListAccount[71] + t)
save.OptionsListAccount[72 = Dungeon credits] = round(save.OptionsListAccount[72 = Dungeon credits]
  + t)
```

**Reads:** `OptionsListAccount`  

### DungCredits2

**Inputs:** `t`

```python
save.OptionsListAccount[73] = round(save.OptionsListAccount[73] + t)
```

**Reads:** `OptionsListAccount`  

### XP

```python
if save.Lv0[0] < 30:
    e = Engine.engine
    i = save.ExpReq0[0] * randomFloatBetween(0.2, 0.35)
elif save.Lv0[0] < 50:
    e = Engine.engine
    i = save.ExpReq0[0] * randomFloatBetween(0.1, 0.16)
elif save.Lv0[0] < 70:
    e = Engine.engine
    i = save.ExpReq0[0] * randomFloatBetween(0.05, 0.09)
elif save.Lv0[0] < 90:
    e = Engine.engine
    i = save.ExpReq0[0] * randomFloatBetween(0.025, 0.04)
elif save.Lv0[0] < 120:
    e = Engine.engine
    i = save.ExpReq0[0] * randomFloatBetween(0.01, 0.02)
else:
    e = Engine.engine
    i = save.ExpReq0[0] * randomFloatBetween(0.0035, 0.006)
e.gameAttributes.DummyNumberSafe = i
e = Engine.engine
e.gameAttributes.DummyNumberSafe = save.DummyNumberSafe / 2.5
save.Exp0[0] += save.DummyNumberSafe
e = Engine.engine
e.gameAttributes.dummyDamageDealt = save.DummyNumberSafe
Engine.engine.gameAttributes.dummyDisplayPopup = "EXP"
Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "ExpType0"
createRecycledActor(
    getActorType(34), 8, 457, 0
)
Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Reads:** `DummyNumberSafe`, `Exp0`, `ExpReq0`, `Lv0`  
