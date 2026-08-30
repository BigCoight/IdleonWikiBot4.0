# DoActionOnActor

1.20b → 1.20c. *1 changed.*

### `Mining`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
… 3 unchanged lines
      and RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
      Engine.engine.gameAttributes.DummyNumber2 = 0
      if randomInt(8, 8) <= 1:
-         save.MonsterHP[floor(n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterID)] = 0
-     e = 0
-     for (e < floor(SkillStats("MiningMaxOre")) and (s = e++
-     randomInt(1, 100) + 100 * max(s - 1, 0) < SkillStats("MiningMultiOre") or s == 0)):
-         _ = Engine.engine
-         _.gameAttributes.DummyNumber2 = save.DummyNumber2 + 1
+         save.MonsterHP[floor(t.ActorEvents_1._MonsterID)] = 0
+     for s in range(floor(SkillStats("MiningMaxOre"))):
+         if not (randomInt(1, 100) + 100 * max(s - 1, 0) < SkillStats("MiningMultiOre")
+             or s == 0):
+             break
+         temp = Engine.engine
+         temp.gameAttributes.DummyNumber2 = save.DummyNumber2 + 1
      for s in range(floor(save.DummyNumber2)):
-         _ = Engine.engine
-         o = o[n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterType].ExpGiven * ExpMulti(1)
-         _.gameAttributes.dummyDamageDealt = o
-         _ = Engine.engine
-         _.gameAttributes.DummyNumber4 = save.MonsterDefinitionsGET[n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterType].ExpType
+         temp = Engine.engine
+         o = save.MonsterDefinitionsGET
+         o = o[t.ActorEvents_1._MonsterType].ExpGiven * ExpMulti(1)
+         temp.gameAttributes.dummyDamageDealt = o
+         temp = Engine.engine
+         o = save.MonsterDefinitionsGET
+         o = o[t.ActorEvents_1._MonsterType].ExpType
+         temp.gameAttributes.DummyNumber4 = o
          giveEXP(
              save.DummyNumber4,
              save.dummyDamageDealt
… 3 unchanged lines
          save.dummyActor.push(
              save.DummyNumber2 - 1
          )
-         save.dummyActor.push(n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterNODE)
+         save.dummyActor.push(t.ActorEvents_1._MonsterNODE)
          save.dummyActor.push(0)
          s = Engine.engine
          s.gameAttributes.dummyDisplayPopup = str(t.getAnimation())
… 1 unchanged lines
          s.gameAttributes.DummyNumber = round(SkillStats("MiningOreValue"))
          createRecycledActor(
              getActorType(44),
-             t.getX() + n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._Monster0ffsetX - 18,
-             save.NodeY[floor(n.__cast(t.behaviors.getBehavior("ActorEvents_1"), C)._MonsterNODE)] - 36, 0
+             t.getX() + t.ActorEvents_1._Monster0ffsetX - 18,
+             save.NodeY[floor(t.ActorEvents_1._MonsterNODE)] - 36, 0
          )
  if "BigPick" == r:
      cache.DNSM.ExtraMinEff = 1
```
