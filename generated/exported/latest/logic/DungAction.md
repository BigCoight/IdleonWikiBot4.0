# DungAction

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ChopTree](#choptree)

---

### ChopTree

**Inputs:** `t` (read, then reused as a counter), `i` (read, then reused as a counter)

```
if t == 0:
    if i >= 14:
        if randomInt(1, 1) == 1:
            e = save.OtherPlayers
            i = e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            e = save.OtherPlayers
            s = e[str(save.UserInfo[0])].getXCenter() - 16
            e = save.OtherPlayers
            s += 45 * (2 * e[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection - 1)
            e = save.OtherPlayers
            DropSomething(
                "PalmTreeD", 1, 0, 0, 0, i, 0, s,
                e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            )
    else:
        Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
        Engine.engine.gameAttributes.dummyDamageDealt = 0
        Engine.engine.gameAttributes.dummyDisplayPopup = "gold_hatchet_needed"
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
elif t == 1:
    if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] > -0.5:
        if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 3:
            cache.DNSM.DungActDN = 26
            cache.DNSM.DungActDN2 = "void_imperium"
            cache.DNSM.DungActDN3 = "frogY"
        elif save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 2:
            cache.DNSM.DungActDN = 18
            cache.DNSM.DungActDN2 = "plat"
            cache.DNSM.DungActDN3 = "frogBIG"
        elif save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 1:
            cache.DNSM.DungActDN = 10
            cache.DNSM.DungActDN2 = "iron"
            cache.DNSM.DungActDN3 = "frogP"
        else:
            cache.DNSM.DungActDN = 7
            cache.DNSM.DungActDN2 = "copper"
            cache.DNSM.DungActDN3 = "frogG"
        if i >= cache.DNSM.DungActDN or i == 9999:
            if not (randomInt(1, ceil(1 + DungeonStat("PartySize") / 1.5)) != 1
                and i != 9999):
                if i < 1000:
                    FirebaseStorage.partyOther("Dungeon1fg", 0, 0, 0)
                CreateMonster(
                    str(cache.DNSM.DungActDN3), 6, 10
                )
                if "frogBIG" == cache.DNSM.DungActDN3:
                    getLastCreatedActor().setFilter([createHueFilter(90)])
        else:
            Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
            Engine.engine.gameAttributes.dummyDamageDealt = 0
            e = Engine.engine
            e.gameAttributes.dummyDisplayPopup = cache.DNSM.DungActDN2
              + "_hatchet_needed"
            Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
elif t == 2:
    if i >= 17:
        if 0.8 + (i - 17) / 50 > randomFloat():
            e = save.OtherPlayers
            i = e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            e = save.OtherPlayers
            s = e[str(save.UserInfo[0])].getXCenter() - 16
            e = save.OtherPlayers
            s += 45 * (2 * e[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection - 1)
            e = save.OtherPlayers
            DropSomething(
                "Tree7D", 1, 0, 0, 0, i, 0, s,
                e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
            )
    else:
        Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
        Engine.engine.gameAttributes.dummyDamageDealt = 0
        Engine.engine.gameAttributes.dummyDisplayPopup = "platinum_hatchet_needed"
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
```

**Uses:** `CreateMonster`, `DropSomething`, `DungeonStat`, `getXCenter`, `setFilter`  
**Reads:** `DNSM`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

**Follows on to:** [PartySize](DungeonStat.md#partysize)

**Engine residue:** `engine-behavior`
