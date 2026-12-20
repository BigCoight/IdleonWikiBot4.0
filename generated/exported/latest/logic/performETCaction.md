# performETCaction

2 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DisableAutoMove](#disableautomove)
- [MonsterRespawnTimeReset](#monsterrespawntimereset)

---

### DisableAutoMove

```python
UserInfo_entry = str(save.UserInfo[0])
if save.PlayerAutoMoveTOGGLE == 1:
    i = save.PlayerMoveMaps[0]
    s = UserInfo_entry
    if i[s] != 3:
        i = save.PlayerMoveMaps[0]
        if i[UserInfo_entry] != 4:
            i = save.PlayerMoveMaps[0]
            e = i[UserInfo_entry] != 6
        else:
            e = false
    else:
        e = false
    if e:
        removeImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[332])
        save.PixelHelperActor[0].ActorEvents_29._UIinventory[332] = addImgInst("UIbuttons7.png")
        attachImageToActor(
            save.PixelHelperActor[0].ActorEvents_29._UIinventory[332],
            save.PixelHelperActor[0], 413, 480, 1
        )
        i = save.OtherPlayers
        e = i[UserInfo_entry]
        i = save.OtherPlayers
        e.ActorEvents_20._MouseClickX = i[UserInfo_entry].getXCenter()
        i = save.OtherPlayers
        e = i[UserInfo_entry].getXCenter() - 18
        save.PixelHelperActor[11].ActorEvents_112._Xcoord = round(e)
        i = save.PlayerMoveMaps[0]
        i[UserInfo_entry] = 1
        i = save.PlayerMoveMaps[2]
        s = UserInfo_entry
        o = UserInfo_entry
        i[s] = save.OtherPlayers[o].ActorEvents_20._PlayerNode
        save.PlayerAutoMoveTOGGLE = 0
        if save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] == 0:
            i = save.OtherPlayers
            i[UserInfo_entry].ActorEvents_20._TargetEnemy = null
```

**Uses:** `addImgInst`, `getXCenter`  
**Reads:** `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `UserInfo`  

**Engine residue:** `engine-behavior`

### MonsterRespawnTimeReset

```python
if len(save.Tasks) != 0:
    save.MonsterDefinitionsGET = MonsterDefinitions.get()
    save.MonsterDefinitionsGET = FirebaseStorage.deepCopyMap(save.MonsterDefinitionsGET)
    if Language() >= 0:
        i = CustomLists
        if "MobNamesLANG" not in i:
            i = CustomLists
            i.MobNamesLANG = LanguageLists2.MobNamesLANG()
        e = save.MonsterDefinitionsGET
        e = keys(e)
        r = len(e)
        u = 0
        while u < r:
            g = e[u++]
            i = cache.DNSM
            i.ItemLangNameDN = CustomLists.MobNamesLANG[0 = performETCaction].indexOf(save.MonsterDefinitionsGET[str(g)].Name)
            if cache.DNSM.ItemLangNameDN >= 0:
                temp = save.MonsterDefinitionsGET[str(g)]
                temp.Name = CustomLists.MobNamesLANG[floor(Language()
                  + 1)][floor(cache.DNSM.ItemLangNameDN)]
    e = save.MonsterDefinitionsGET
    e = keys(e)
    r = len(e)
    u = 0
    while u < r:
        g = e[u++]
        if g in CustomLists.RANDOlist[0]:
            i = save.MonsterDefinitionsGET[str(g)]
            i.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + AchieveStatus(44 = Two-Time Savior)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[0][1][11] * save.Tasks[2][0][1]
                    ) / 100
                )
        elif g in CustomLists.RANDOlist[1]:
            temp = save.MonsterDefinitionsGET[str(g)]
            temp.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + AchieveStatus(109 = Two Desserts!)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[1][1][11] * save.Tasks[2][1][1]
                    ) / 100
                )
        elif g in CustomLists.RANDOlist[15]:
            i = save.MonsterDefinitionsGET[str(g)]
            i.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[2][1][11] * save.Tasks[2][2][1]
                    ) / 100
                )
        elif g in CustomLists.DeathNoteMobs[3]:
            temp = save.MonsterDefinitionsGET[str(g)]
            temp.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[3 = Dist][1][11]
                          * save.Tasks[2][3][1]
                    ) / 100
                )
        elif g in CustomLists.DeathNoteMobs[4]:
            i = save.MonsterDefinitionsGET[str(g)]
            i.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + 2 * AchieveStatus(308 = Lavathian Skulls)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[4][1][11] * save.Tasks[2][4][1]
                    ) / 100
                )
        elif g in CustomLists.DeathNoteMobs[5]:
            i = save.MonsterDefinitionsGET[str(g)]
            i.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + 2 * AchieveStatus(308 = Lavathian Skulls)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[5 = coin][1][11]
                          * save.Tasks[2][5][1]
                    ) / 100
                )
        elif "caveB" == g:
            i = save.MonsterDefinitionsGET.caveB
            i.RespawnTime = save.MonsterDefinitionsGET.caveB.RespawnTime
                / (
                    1
                    + (
                        Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + AchieveStatus(44 = Two-Time Savior)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[0][1][11] * save.Tasks[2][4][1]
                    ) / 100
                )
        elif "caveC" == g:
            i = save.MonsterDefinitionsGET.caveC
            i.RespawnTime = save.MonsterDefinitionsGET.caveC.RespawnTime
                / (
                    1
                    + (
                        Holes("TempleTorchBonuses", 2, 0)
                        + Holes("B_UPG", 44, 10)
                        + Shrine(7 = Undead Shrine)
                        + chipBonuses("resp")
                        + EtcBonus("47" = % MOB RESPAWN)
                        + AchieveStatus(44 = Two-Time Savior)
                        + cache.DNSM.StarSigns.MobRespawn
                        + CustomLists.TaskShopDesc[0][1][11] * save.Tasks[2][4][1]
                    ) / 100
                )
        elif "caveD" == g:
            i = save.MonsterDefinitionsGET.caveD
            i.RespawnTime = save.MonsterDefinitionsGET.caveD.RespawnTime
                / (
                    1
                    + (
                        Holes2("Cglunko_Respawn", 0, 0)
                        + Holes("B_UPG", 100, 25)
                    ) / 100
                )
        elif g in CustomLists.DeathNoteMobs[6]:
            if len(save.Spelunk) != 0:
                i = save.MonsterDefinitionsGET[str(g)]
                i.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                    / (
                        1
                        + (
                            0.65 * (
                                Holes("B_UPG", 44, 10)
                                + Shrine(7 = Undead Shrine)
                                + chipBonuses("resp")
                                + EtcBonus("47" = % MOB RESPAWN)
                                + 2 * AchieveStatus(308 = Lavathian Skulls)
                                + cache.DNSM.StarSigns.MobRespawn
                            )
                            + Spelunk("BigFishBonuses", 0, 0)
                            + CustomLists.TaskShopDesc[6][1][11] * save.Tasks[2][6][1]
                        ) / 100
                    )
        elif "fm_rat" == g and len(save.RoyalG) != 0:
            i = save.MonsterDefinitionsGET[str(g)]
            i.RespawnTime = RoyalG("RatResp", 0, 0)
        i = save.MonsterDefinitionsGET.riftAll
        i.RespawnTime = RiftStuff("mobRespBase", 0)
            / (
                1
                + (
                    GetSetBonus("DIABOLICAL_SET", "Bonus", 0, 0)
                    + Holes("B_UPG", 44, 10)
                    + Shrine(7 = Undead Shrine)
                    + chipBonuses("resp")
                    + EtcBonus("47" = % MOB RESPAWN)
                    + AchieveStatus(44 = Two-Time Savior)
                    + cache.DNSM.StarSigns.MobRespawn
                    + CustomLists.TaskShopDesc[0][1][11] * save.Tasks[2][0][1]
                ) / 100
            )
        if not (prayersReal(0, 1) == 0
            and prayersReal(7, 1) == 0
            and prayersReal(8, 1) == 0):
            i = save.MonsterDefinitionsGET[str(g)]
            i.MonsterHPTotal = save.MonsterDefinitionsGET[str(g)].MonsterHPTotal
                * (
                    1
                    + (
                        prayersReal(0, 1)
                        + prayersReal(7, 1)
                        + prayersReal(8, 1)
                    ) / 100
                )
        if save.NONdummies[55] > 0:
            i = save.MonsterDefinitionsGET[str(g)]
            i.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / max(
                    1, 1
                    + Talent(2, 47 = BOSSING VAIN)
                    * save.NONdummies[55] / 100
                )
        if "w7a6" == g:
            g = save.MonsterDefinitionsGET[str(g)]
            g.MonsterHPTotal = Thingies("Clamz_HP", 0, 0)
    if len(save.Holes) != 0:
        i = save.MonsterDefinitionsGET.Motherlode
        i.Defence = Holes("MotherlodeEffBase", 0, 0)
        i = save.MonsterDefinitionsGET.Bug14
        i.Defence = Holes("MotherlodeEffBase", 1, 0)
        i = save.MonsterDefinitionsGET.MotherlodeTREE
        i.Defence = Holes("MotherlodeEffBase", 2, 0)
        i = save.MonsterDefinitionsGET.MotherlodeFISH
        i.Defence = Holes("MotherlodeEffBase", 3, 0) / 4
        CustomMaps.FishPools.MotherlodeFISH[3][0] = Holes("MotherlodeEffBase", 3, 0) / 4
        CustomMaps.FishPools.MotherlodeFISH[3][1] = Holes("MotherlodeEffBase", 3, 0)
          / 4 + 100
        CustomMaps.FishPools.MotherlodeFISH[3][2] = Holes("MotherlodeEffBase", 3, 0)
          / 4 + 200
changemonsterDEF()
```

**Uses:** `AchieveStatus`, `EtcBonus`, `GetSetBonus`, `Holes`, `Holes2`, `Language`, `RiftStuff`, `RoyalG`, `Shrine`, `Spelunk`, `Talent`, `Thingies`, `changemonsterDEF`, `chipBonuses`, `indexOf`, `prayersReal`  
**Reads:** `CustomLists`, `CustomMaps`, `DNSM`, `Holes`, `MonsterDefinitionsGET`, `NONdummies`, `RoyalG`, `Spelunk`, `Tasks`  

**Engine residue:** `index-search`, `post-increment`, `uncounted-loop`
