# DoActionOnActor

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Mining](#mining)

---

### Mining

**Inputs:** `t`, `i` (read, then reused as a counter), `r`

```
if "BigPick" == r:
    cache.DNSM.ExtraMinEff = 1 + i / 100
if randomFloatBetween(0, 1) < RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") and RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
    Engine.engine.gameAttributes.DummyNumber2 = 0
    if randomInt(8, 8) <= 1:
        save.MonsterHP[floor(n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterID)] = 0
    e = 0
    for (e < floor(SkillStats("MiningMaxOre")) and (s = e++
    randomInt(1, 100) + 100 * max(s - 1, 0) < SkillStats("MiningMultiOre") or s == 0)):
        _ = Engine.engine
        _.gameAttributes.DummyNumber2 = save.DummyNumber2 + 1
    for s in range(floor(save.DummyNumber2)):
        _ = Engine.engine
        o = o[n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterType].ExpGiven
          * ExpMulti(1)
        _.gameAttributes.dummyDamageDealt = o
        _ = Engine.engine
        _.gameAttributes.DummyNumber4 = save.MonsterDefinitionsGET[n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterType].ExpType
        giveEXP(
            save.DummyNumber4,
            save.dummyDamageDealt
        )
        Engine.engine.gameAttributes.dummyActor = []
        save.dummyActor.push(s)
        save.dummyActor.push(
            save.DummyNumber2 - 1
        )
        save.dummyActor.push(n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterNODE)
        save.dummyActor.push(0)
        s = Engine.engine
        s.gameAttributes.dummyDisplayPopup = str(t.getAnimation())
        s = Engine.engine
        s.gameAttributes.DummyNumber = round(SkillStats("MiningOreValue"))
        createRecycledActor(
            getActorType(44),
            t.getX() + n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._Monster0ffsetX
              - 18,
            save.NodeY[floor(n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterNODE)]
              - 36, 0
        )
if "BigPick" == r:
    cache.DNSM.ExtraMinEff = 1
```

**Uses:** `ExpMulti`, `RunCodeOfTypeXforThingY`, `SkillStats`, `__cast`, `getAnimation`, `getBehavior`, `getX`, `giveEXP`, `push`  
**Reads:** `DNSM`, `DummyNumber2`, `DummyNumber4`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeY`, `dummyActor`, `dummyDamageDealt`  

**Engine residue:** `engine-behavior`, `engine-cast`, `engine-namespace`, `post-increment`, `uncounted-loop`
