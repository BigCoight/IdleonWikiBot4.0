# DungAction

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ChopTree](#choptree)

---

### ChopTree

**Inputs:** `t` (read, then reused as a counter), `i` (read, then reused as a counter)

```
if (t == 0):
    if (i >= 14):
        if (randomInt(1, 1) == 1):
            i = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            s = save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            s += 45
                * (
                    2
                    * n.__cast(
                        save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                    )._PlayerDirection - 1
                )
            DropSomething(
                "PalmTreeD", 1, 0, 0, 0, i, 0, s,
                n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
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
    if n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] > -0.5:
        if n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] == 3:
            cache.DNSM.DungActDN = 26
            cache.DNSM.DungActDN2 = "void_imperium"
            cache.DNSM.DungActDN3 = "frogY"
        elif n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] == 2:
            cache.DNSM.DungActDN = 18
            cache.DNSM.DungActDN2 = "plat"
            cache.DNSM.DungActDN3 = "frogBIG"
        elif n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] == 1:
            cache.DNSM.DungActDN = 10
            cache.DNSM.DungActDN2 = "iron"
            cache.DNSM.DungActDN3 = "frogP"
        else:
            cache.DNSM.DungActDN = 7
            cache.DNSM.DungActDN2 = "copper"
            cache.DNSM.DungActDN3 = "frogG"
        if i >= cache.DNSM.DungActDN or i == 9999:
            randomInt(1, ceil(1 + DungeonStat("PartySize")
              / 1.5)) != 1 and i != 9999 or (if i < 1000:
                FirebaseStorage.partyOther("Dungeon1fg", 0, 0, 0)
            CreateMonster(
                str(cache.DNSM.DungActDN3), 6, 10
            )
            if "frogBIG" == cache.DNSM.DungActDN3:
                getLastCreatedActor().setFilter([createHueFilter(90)]))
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
            i = n.__cast(
                save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
            )._PlayerNode
            s = save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
            s += 45
                * (
                    2
                    * n.__cast(
                        save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                    )._PlayerDirection - 1
                )
            DropSomething(
                "Tree7D", 1, 0, 0, 0, i, 0, s,
                n.__cast(
                    save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
                )._PlayerNode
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

**Uses:** `CreateMonster`, `DropSomething`, `DungeonStat`, `__cast`, `getBehavior`, `getXCenter`, `setFilter`  
**Reads:** `DNSM`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

**Follows on to:** [PartySize](DungeonStat.md#partysize)

**Engine residue:** `engine-behavior`, `engine-cast`
