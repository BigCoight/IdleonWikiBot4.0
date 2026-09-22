# CreateDmgPixel

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CreateDmgPixel](#createdmgpixel)

---

### CreateDmgPixel

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`, `i`

```python
if t.ActorEvents_1._PetStatus == 0:
    s = CustomLists.NonDMGLinemonsterTypes
    r = save.MonsterDefinitionsGET
    s = r[t.ActorEvents_1._MonsterType].Type in s
else:
    s = true
if not s:
    if "PartyMemberDmg" in save.DummyList:
        if randomFloat() < 0.15:
            Engine.engine.gameAttributes.dummyCritDmgMulti = 2
        else:
            Engine.engine.gameAttributes.dummyCritDmgMulti = 1
        save.MonsterHP[floor(t.ActorEvents_1._MonsterID)] -= save.dummyDamageDealt
        createRecycledActor(
            getActorType(10), t.getX()
            + t.ActorEvents_1._Monster0ffsetX, t.getY()
              - t.ActorEvents_1._Monster0ffsetY
              + 25, 0
        )
    else:
        if "StatusMark" in t.ActorEvents_1._StatusList:
            i.push(1 + Talent(2, 454 = YOU'RE NEXT) / 100)
        for r in range(floor(e)):
            Engine.engine.gameAttributes.DummyListDMGpixel = []
            save.DummyListDMGpixel.push(r)
            if e == 1:
                save.DummyListDMGpixel.push(1)
            else:
                save.DummyListDMGpixel.push(0)
            if t.ActorEvents_1._IsWorshipMob != 1:
                if randomInt(0, 1000) / 10 < CritChance():
                    if randomInt(0, 1000) / 10 < CritChance() - 100
                        and save.SkillLevels[640] > 0.5:
                        if save.CurrentMap == 160:
                            ProgressStarsign(40, 100)
                        r = Engine.engine
                        r.gameAttributes.dummyCritDmgMulti = CritDamage() + max(
                            2,
                            min(6, Talent(2, 640 = MEGA CRIT) / 100)
                        )
                    else:
                        r = Engine.engine
                        r.gameAttributes.dummyCritDmgMulti = CritDamage()
                else:
                    Engine.engine.gameAttributes.dummyCritDmgMulti = 1
            elif save.dummyCritDmgMulti == -1:
                Engine.engine.gameAttributes.dummyCritDmgMulti = 1
            if Dungon() != -1:
                if cache.DNSM.blokcritretDUNG == 1:
                    r = Engine.engine
                    r.gameAttributes.dummyCritDmgMulti = CritDamage()
                    r = Engine.engine
                    r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                        * (cache.DNSM.DungeonStats.retaliate / 100)
                elif cache.DNSM.blokcritretDUNG == -5:
                    Engine.engine.gameAttributes.dummyCritDmgMulti = 1
                    r = Engine.engine
                    r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                        * (cache.DNSM.DungeonStats.retaliate / 100)
                r = Engine.engine
                r.gameAttributes.PlayerMP = min(
                    PlayerMPmax(),
                    save.PlayerMP
                    + PlayerMPmax()
                    * cache.DNSM.DungeonStats.manaGodU / 100
                )
            r = Engine.engine
            r.gameAttributes.dummyDamageDealt = DamageDealed("RNG")
                * save.dummyCritDmgMulti
            for index in range(len(i)):
                if "Line" in str(i[index]):
                    if "Line" + save.DummyListDMGpixel[0] in str(i[index]):
                        l = Engine.engine
                        l.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                            * StringTools.replace(str(i[index]), "Line"
                              + save.DummyListDMGpixel[0], "")
                else:
                    l = Engine.engine
                    l.gameAttributes.dummyDamageDealt = save.dummyDamageDealt * i[index]
            r = save.MonsterDefinitionsGET
            if "a" in str(r[t.ActorEvents_1._MonsterType].SpecialType):
                if Dungon() == -1:
                    r = Engine.engine
                    r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                        * DamageMultipliers("Boss")[0]
                        * (
                            1
                            + (
                                cache.DNSM.StarSigns.BossDamage
                                + StampBonus("BossDmg")
                                + Summoning("VaultUpgBonus", 22, 0)
                            ) / 100
                        )
                else:
                    r = Engine.engine
                    r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                        * (1 + DungeonStat("BossDMG") / 100)
            if Dungon() == 3 and "iceknight" == t.ActorEvents_1._MonsterType:
                r = Engine.engine
                r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                    * (1 + 0.5 * save.PixelHelperActor[9].ActorEvents_498._GenINFO[94][2])
                    * (1 + save.PixelHelperActor[9].ActorEvents_498._GenINFO[94][3])
            if Windwalker("CompassTempest", 0, 0) == 1:
                r = save.MonsterDefinitionsGET
                if r[t.ActorEvents_1._MonsterType].DeathFrame == -1:
                    if save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][0] > 0
                        and Windwalker("CurrentEffect", 0, 0) == Windwalker("TitanWeakness", save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][1], 0):
                        r = Engine.engine
                        r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                            * (
                                1
                                + Windwalker(
                                    "EffectAmount",
                                    Windwalker("CurrentEffect", 0, 0), 0
                                ) / 100
                            )
                elif Windwalker("CurrentEffect", 0, 0) == save.PixelHelperActor[26].ActorEvents_713._GenINFO[15]:
                    r = Engine.engine
                    r.gameAttributes.dummyDamageDealt = save.dummyDamageDealt
                        * (
                            1
                            + Windwalker(
                                "EffectAmount",
                                Windwalker("CurrentEffect", 0, 0), 0
                            ) / 100
                        )
            r = cache.DNSM
            temp = save.MonsterDefinitionsGET
            r.arbAcc3 = temp[t.ActorEvents_1._MonsterType].Defence
            if t.ActorEvents_1._IsWorshipMob == 1:
                Engine.engine.gameAttributes.dummyDamageDealt = 1
                if save.DummyText.indexOf("WorshipTowerDMG") == 0:
                    r = Engine.engine
                    r.gameAttributes.dummyDamageDealt = round(
                        StringTools.replace(save.DummyText, "WorshipTowerDMG", "")
                        * save.dummyCritDmgMulti
                    )
                elif save.QuestComplete.Royal_Worm5 == 0:
                    save.QuestStatus.Royal_Worm5[1] += 1
                if t.ActorEvents_1._WorshipMOD == 2:
                    if t.ActorEvents_1._PersNum >= 0:
                        t.ActorEvents_1._PersNum += 1
                        if t.ActorEvents_1._PersNum > 5:
                            t.ActorEvents_1._PersNum = -3
                            Engine.engine.gameAttributes.dummyDamageDealt = 0
                            t.set_alpha(0.5)
                    else:
                        Engine.engine.gameAttributes.dummyDamageDealt = 0
                elif t.ActorEvents_1._WorshipMOD == 5:
                    if t.getXVelocity() > 0:
                        t.setX(round(min(save.NodeLength[floor(t.ActorEvents_1._MonsterNODE)]
                          - 10, t.getX() + 10)))
                    else:
                        t.setX(round(max(save.NodeX[floor(t.ActorEvents_1._MonsterNODE)]
                          + 10, t.getX() - 10)))
            if t.ActorEvents_1._IsWorshipMob == 0
                and ArbitraryCode("HitChancePCT") < randomInt(1, 100):
                UnlockHint(0, 9)
                Engine.engine.gameAttributes.dummyDamageDealt = 0
            cache.DNSM.arbAcc3 = 0.444
            if "StatusBlockFull" in t.ActorEvents_1._StatusList:
                if save.CurrentMap == 165:
                    shoutToScene("_customEvent_HitShieldMob")
                if Dungon() != -1:
                    Engine.engine.gameAttributes.dummyDamageDealt = 0
                else:
                    Engine.engine.gameAttributes.dummyDamageDealt = 10
            if Dungon() != -1 and cache.DNSM.DungeonStats.critGodU > 0.5:
                if save.dummyCritDmgMulti <= 1:
                    Engine.engine.gameAttributes.dummyDamageDealt = 0
            r = save.MonsterDefinitionsGET
            temp = t.ActorEvents_1._MonsterType
            if "Monster" == r[temp].Type:
                r = save.MonsterDefinitionsGET
                temp = t.ActorEvents_1._MonsterType
                if r[temp].DeathFrame == -1:
                    if save.CurrentMap == 72:
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[11] = 1
                        ActionBlock(
                            "AddDPSDummyDmg", "no",
                            save.dummyDamageDealt, 0
                        )
                    elif Windwalker("CompassTempest", 0, 0) == 1:
                        save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][5] -= save.dummyDamageDealt
                    elif save.CurrentMap == 165:
                        shoutToScene("_customEvent_HitShieldMob")
                    else:
                        r = Engine.engine
                        r.gameAttributes.BossHP = save.BossHP - save.dummyDamageDealt
                elif "BugNest" in t.ActorEvents_1._MonsterType:
                    r = cache.DNSM
                    temp = save.MonsterDefinitionsGET
                    r.DmgPxNestz = temp[t.ActorEvents_1._MonsterType].DeathFrame
                    if save.BugInfo[0][floor(cache.DNSM.DmgPxNestz)] == -10:
                        save.PixelHelperActor[4].ActorEvents_229._GenInfo[29] = 1
                        save.BugInfo[0][floor(cache.DNSM.DmgPxNestz)] = SkillStats("CatchingNestTime")
                        save.BugInfo[1][floor(cache.DNSM.DmgPxNestz)] = 0
                    save.BugInfo[1][floor(cache.DNSM.DmgPxNestz)] += save.dummyDamageDealt
                else:
                    save.MonsterHP[floor(t.ActorEvents_1._MonsterID)] -= save.dummyDamageDealt
                    if "StatusMultiCombat" in t.ActorEvents_1._StatusList:
                        if Dungon() != -1:
                            if "rockS" == t.ActorEvents_1._MonsterType:
                                FirebaseStorage.partyDealDamage(
                                    round(save.dummyDamageDealt),
                                    round(t.getXCenter()),
                                    round(t.getYCenter()), 1
                                )
                            else:
                                FirebaseStorage.partyDealDamage(
                                    round(save.dummyDamageDealt),
                                    round(t.getXCenter()),
                                    round(t.getYCenter()), 0
                                )
                        else:
                            FirebaseStorage.partyDealDamage(
                                round(min(999999999, save.dummyDamageDealt)),
                                round(t.getXCenter()),
                                round(t.getYCenter()), 0
                            )
            if Dungon() == -1:
                if "Tutorial" not in getCurrentSceneName()
                    and save.dummyDamageDealt > save.Tasks[0][1][0]:
                    TaskProgress(
                        1, 0, "total",
                        save.dummyDamageDealt
                    )
            elif Dungon() != -1:
                if save.dummyDamageDealt >= 25000:
                    Reg_ach_add_status(184, 1)
                elif save.dummyDamageDealt >= 1000:
                    Reg_ach_add_status(124, 1)
                elif save.dummyDamageDealt >= 100:
                    Reg_ach_add_status(57, 1)
            if round(save.dummyDamageDealt) == 777:
                Reg_ach_add_status(46, 1)
            if not (save.PixelHelperActor[7].ActorEvents_340._GenINFO[84] == 1
                and t.ActorEvents_1._IsWorshipMob == 1):
                createRecycledActor(
                    getActorType(10), t.getX()
                    + t.ActorEvents_1._Monster0ffsetX, t.getY()
                      - t.ActorEvents_1._Monster0ffsetY
                      + 25, 0
                )
        Engine.engine.gameAttributes.DummyText = "blah"
return "done"
```

**Uses:** `ActionBlock`, `ArbitraryCode`, `CritChance`, `CritDamage`, `DamageDealed`, `DamageMultipliers`, `DungeonStat`, `Dungon`, `PlayerMPmax`, `ProgressStarsign`, `Reg_ach_add_status`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `TaskProgress`, `UnlockHint`, `Windwalker`, `getX`, `getXCenter`, `getXVelocity`, `getY`, `getYCenter`, `indexOf`, `push`, `setX`, `set_alpha`  
**Reads:** `BossHP`, `BugInfo`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyList`, `DummyListDMGpixel`, `DummyText`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeLength`, `NodeX`, `PixelHelperActor`, `PlayerMP`, `QuestComplete`, `QuestStatus`, `SkillLevels`, `Tasks`, `dummyCritDmgMulti`, `dummyDamageDealt`  

**Follows on to:** [BossDMG](DungeonStat.md#bossdmg), [CatchingNestTime](SkillStats.md#catchingnesttime), [HitChancePCT](ArbitraryCode.md#hitchancepct), [RNG](DamageDealed.md#rng)

**Engine residue:** `engine-behavior`, `engine-namespace`, `index-search`
