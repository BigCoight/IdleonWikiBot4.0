# DoActionOnActor

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Mining](#mining)

---

### Mining

**Inputs:** `t`, `i` (read, then reused as a counter), `r`

```python
if "BigPick" == r:
    cache.DNSM.ExtraMinEff = 1 + i / 100
if randomFloatBetween(0, 1) < RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining")
    and RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
    Engine.engine.gameAttributes.DummyNumber2 = 0
    if randomInt(8, 8) <= 1:
        save.MonsterHP[floor(t.ActorEvents_1._MonsterID)] = 0
    for s in range(floor(SkillStats("MiningMaxOre"))):
        if not (randomInt(1, 100) + 100 * max(s - 1, 0) < SkillStats("MiningMultiOre")
            or s == 0):
            break
        temp = Engine.engine
        temp.gameAttributes.DummyNumber2 = save.DummyNumber2 + 1
    for s in range(floor(save.DummyNumber2)):
        temp = Engine.engine
        o = save.MonsterDefinitionsGET
        o = o[t.ActorEvents_1._MonsterType].ExpGiven * ExpMulti(1)
        temp.gameAttributes.dummyDamageDealt = o
        temp = Engine.engine
        o = save.MonsterDefinitionsGET
        o = o[t.ActorEvents_1._MonsterType].ExpType
        temp.gameAttributes.DummyNumber4 = o
        giveEXP(
            save.DummyNumber4,
            save.dummyDamageDealt
        )
        Engine.engine.gameAttributes.dummyActor = []
        save.dummyActor.push(s)
        save.dummyActor.push(
            save.DummyNumber2 - 1
        )
        save.dummyActor.push(t.ActorEvents_1._MonsterNODE)
        save.dummyActor.push(0)
        s = Engine.engine
        s.gameAttributes.dummyDisplayPopup = str(t.getAnimation())
        s = Engine.engine
        s.gameAttributes.DummyNumber = round(SkillStats("MiningOreValue"))
        createRecycledActor(
            getActorType(44),
            t.getX() + t.ActorEvents_1._Monster0ffsetX - 18,
            save.NodeY[floor(t.ActorEvents_1._MonsterNODE)] - 36, 0
        )
if "BigPick" == r:
    cache.DNSM.ExtraMinEff = 1
```

**Uses:** `ExpMulti`, `RunCodeOfTypeXforThingY`, `SkillStats`, `getAnimation`, `getX`, `giveEXP`, `push`  
**Reads:** `DNSM`, `DummyNumber2`, `DummyNumber4`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeY`, `dummyActor`, `dummyDamageDealt`  

**Follows on to:** [MiningMaxOre](SkillStats.md#miningmaxore), [MiningMultiOre](SkillStats.md#miningmultiore), [MiningOreValue](SkillStats.md#miningorevalue)

**Engine residue:** `engine-namespace`
