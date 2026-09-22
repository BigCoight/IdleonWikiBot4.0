# DealDmgToPlayer

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DealDmgToPlayer](#dealdmgtoplayer)

---

### DealDmgToPlayer

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
t = save.PlayerMoveMaps[0]
i = str(save.UserInfo[0])
if t[i] != 7 and save.TakeDmgTimer < 0.01:
    if null == cache.DNSM.HurtPlayerDN:
        cache.DNSM.HurtPlayerDN = 1
    if Dungon() != -1:
        if e > 0:
            Engine.engine.gameAttributes.dummyCritDmgMulti = -1
            Engine.engine.gameAttributes.dummyDamageDealt = e
            if DungeonCalc("TraitBonus", 24) == 1:
                Engine.engine.gameAttributes.dummyDamageDealt = 1
            t = cache.DNSM
            t.blockStackVAL = cache.DNSM.blockStackVAL + 1
            if TotalStats("Defence") > 100 * randomFloat():
                if save.PixelHelperActor[9].ActorEvents_498._GenINFO[96] == 11:
                    DungAction("Dungeon3", 1, 11)
                Engine.engine.gameAttributes.dummyDamageDealt = 0
                if getValueForScene(save.SceneEvents_n, "_RoomID") == 30:
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = 10000
            else:
                if save.PixelHelperActor[9].ActorEvents_498._GenINFO[96] == 1:
                    DungAction("Dungeon3", 1, 1)
                cache.DNSM.sneakCRVAL = 0
                if Dungon() == 2:
                    if getValueForScene(save.SceneEvents_n, "_RoomID") == 11:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = -5
                    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 30:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = 0
                    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 12:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
            t = Engine.engine
            t.gameAttributes.PlayerHP = save.PlayerHP - save.dummyDamageDealt
            e = getActorType(10)
            t = save.OtherPlayers
            s = t[str(save.UserInfo[0])].getXCenter()
            t = save.OtherPlayers
            createRecycledActor(
                e, s,
                t[str(save.UserInfo[0])].getY() + -5, 0
            )
            t = Engine.engine
            t.gameAttributes.TakeDmgTimer = ActionWaitTime("Invuln")
            if save.PlayerHP < 0:
                Engine.engine.gameAttributes.PlayerHP = 0
            if "DmgOwieOwieOffOuch4530983" == save.DummyText:
                if save.dummyDamageDealt == 0:
                    cache.DNSM.blokcritretDUNG = 1
                else:
                    cache.DNSM.blokcritretDUNG = -5
                cache.DNSM.BlCrDungDL = []
                cache.DNSM.BlCrDungDL.push(
                    cache.DNSM.DungeonStats.retaliate / 100
                )
                Engine.engine.gameAttributes.DummyText = "nonn"
                t = Engine.engine
                t.gameAttributes.DummyText = str(CreateDmgPixel(1, save.DummyList[0], cache.DNSM.BlCrDungDL))
                cache.DNSM.blokcritretDUNG = 0
    elif MonsterDamage(e * cache.DNSM.HurtPlayerDN) > 0:
        save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[17] = 1
        if not (save.Tasks[1][1][6] != 6 and save.Tasks[1][2][6] != 6):
            save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[22] = 1
        t = Engine.engine
        i = ActionWaitTime("Invuln")
        t.gameAttributes.TakeDmgTimer = i
        if GetBuffBonuses(469, 1) != 0:
            t = cache.DNSM
            t.HurtPlayerDN2 = MonsterDamage(e
              * cache.DNSM.HurtPlayerDN)
              - min(MonsterDamage(e * cache.DNSM.HurtPlayerDN)
              * (GetBuffBonuses(469, 1) / 100), save.PlayerMP)
            t = Engine.engine
            t.gameAttributes.PlayerMP = max(
                save.PlayerMP
                - MonsterDamage(
                    e
                    * cache.DNSM.HurtPlayerDN
                )
                * (GetBuffBonuses(469, 1) / 100), 0
            )
            t = Engine.engine
            i = save.PlayerHP - cache.DNSM.HurtPlayerDN2
        else:
            t = Engine.engine
            i = save.PlayerHP - MonsterDamage(
                e
                * cache.DNSM.HurtPlayerDN
            )
        t.gameAttributes.PlayerHP = i
        Engine.engine.gameAttributes.dummyCritDmgMulti = -1
        t = Engine.engine
        t.gameAttributes.dummyDamageDealt = MonsterDamage(
            e
            * cache.DNSM.HurtPlayerDN
        )
        if save.dummyDamageDealt > 9999999:
            Engine.engine.gameAttributes.dummyDamageDealt = 9999999
        e = getActorType(10)
        t = save.OtherPlayers
        s = t[str(save.UserInfo[0])].getXCenter()
        t = save.OtherPlayers
        createRecycledActor(
            e, s,
            t[str(save.UserInfo[0])].getY() + -5, 0
        )
        if save.PlayerHP < 0:
            Engine.engine.gameAttributes.PlayerHP = 0
return "done"
```

**Uses:** `ActionWaitTime`, `CreateDmgPixel`, `DungAction`, `DungeonCalc`, `Dungon`, `GetBuffBonuses`, `MonsterDamage`, `TotalStats`, `getXCenter`, `getY`, `push`  
**Reads:** `DNSM`, `DummyList`, `DummyNumbersStatManager`, `DummyText`, `OtherPlayers`, `PixelHelperActor`, `PlayerHP`, `PlayerMP`, `PlayerMoveMaps`, `SceneEvents_n`, `TakeDmgTimer`, `Tasks`, `UserInfo`, `dummyDamageDealt`  

**Follows on to:** [Defence](TotalStats.md#defence), [Invuln](ActionWaitTime.md#invuln)

**Engine residue:** `engine-behavior`
