# ActorEvents_345

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customBlock_Reg_ach_add_status](#_customblock_reg_ach_add_status)
- [_customBlock_steamachieve](#_customblock_steamachieve)

---

### _customBlock_Reg_ach_add_status

**Inputs:** `e`, `t`

**Tables:** `RegAchieves[*][0]`, `RegAchieves[*][1]`, `UnlockinRNGitems`

```python
if save.AchieveReg[floor(e)] != -1 and t != 0:
    save.AchieveReg[floor(e)] = floor(save.AchieveReg[floor(e)] + t)
    if save.AchieveReg[floor(e)] >= CustomLists.RegAchieves[floor(e)][1]:
        if "Tutorial" not in getCurrentSceneName()
            and "PlayerSelect" != getCurrentSceneName()
            and "PlayerSwap" != getCurrentSceneName()
            and "GemShop" != getCurrentSceneName()
            and "PlayerSwap" != getCurrentSceneName():
            save.PixelHelperActor[21].ActorEvents_510._GenINFO[0].push(e)
        save.AchieveReg[floor(e)] = -1
if save.AchieveReg[floor(e)] == -1:
    if FirebaseStorage.isElectron() == 1
        and "FILLERZZZ_ACH" != CustomLists.RegAchieves[floor(e)][0]:
        FirebaseStorage.areaCheck(
            "_ach"
            + save.Number2Letter[round(27 + floor(e / 70))]
              + round(e - 70 * floor(e / 70))
        )
    while len(save.BGunlocked) < 50:
        save.BGunlocked.push(0)
    if e == 17:
        save.BGunlocked[2] = 1
    elif e == 20:
        save.BGunlocked[1] = 1
    elif e == 22:
        save.BGunlocked[3] = 1
    elif e == 26:
        save.BGunlocked[5] = 1
    elif e == 30:
        save.BGunlocked[4] = 1
    elif e == 93:
        save.BGunlocked[13] = 1
    elif e == 95:
        save.BGunlocked[8] = 1
    elif e == 97:
        save.BGunlocked[9] = 1
    elif e == 100:
        save.BGunlocked[10] = 1
    elif e == 56:
        save.AnvilCraftStatus[0][59] = 2
    elif e == 110:
        save.AnvilCraftStatus[1][44] = 2
    elif e == 179:
        save.AnvilCraftStatus[2][59] = 2
    elif e == 149:
        steamachieve(52, 5)
    elif e == 150:
        steamachieve(53, 5)
    elif e == 167:
        steamachieve(54, 5)
    elif e == 168:
        steamachieve(55, 5)
    elif e == 182:
        steamachieve(56, 5)
    elif e == 156:
        save.BGunlocked[15] = 1
    elif e == 157:
        save.BGunlocked[16] = 1
    elif e == 180:
        save.BGunlocked[17] = 1
    elif e == 181:
        save.BGunlocked[18] = 1
    elif e == 162:
        save.BGunlocked[19] = 1
    elif e == 211:
        save.BGunlocked[20] = 1
    elif e == 238:
        save.BGunlocked[21] = 1
    elif e == 228:
        save.BGunlocked[22] = 1
    elif e == 288:
        save.BGunlocked[23] = 1
    elif e == 302:
        save.BGunlocked[24] = 1
    elif e == 282:
        save.BGunlocked[25] = 1
    elif e == 361:
        save.BGunlocked[26] = 1
    elif e == 382:
        save.BGunlocked[27] = 1
    elif e == 378:
        save.BGunlocked[28] = 1
    elif e == 353:
        save.BGunlocked[29] = 1
    elif e in CustomLists.UnlockinRNGitems
        and save.DungUpg[0][CustomLists.UnlockinRNGitems.indexOf(e)] < 0:
        save.DungUpg[0][CustomLists.UnlockinRNGitems.indexOf(e)] = 0
```

**Uses:** `indexOf`, `push`, `steamachieve`  
**Reads:** `AchieveReg`, `AnvilCraftStatus`, `BGunlocked`, `CustomLists`, `DungUpg`, `Number2Letter`, `PixelHelperActor`  

### _customBlock_steamachieve

**Inputs:** `e`, `t`

**Tables:** `AchSteam2Reg[*]`, `SteamAchieves[*][0]`

```python
if save.SteamAchieve[floor(e)] != -1:
    save.SteamAchieve[floor(e)] = floor(save.SteamAchieve[floor(e)] + t)
    if FirebaseStorage.isElectron() == 1
        and "Tutorial" not in getCurrentSceneName()
        and "PlayerSelect" != getCurrentSceneName()
        and "PlayerSwap" != getCurrentSceneName()
        and "GemShop" != getCurrentSceneName()
        and "PlayerSwap" != getCurrentSceneName()
        and save.SteamAchieve[floor(e)] >= CustomLists.SteamAchieves[floor(e)][0]:
        FirebaseStorage.areaCheck("Achieve" + round(e))
        save.SteamAchieve[floor(e)] = -1
        cache.DNSM.SteamAchievedTrigger = e
        save.PixelHelperActor[7].shout("_customEvent_SteamAchieveDrops")
        Reg_ach_add_status(
            CustomLists.AchSteam2Reg[floor(e)], 2
        )
elif save.SteamAchieve[floor(e)] == -1
    and FirebaseStorage.isElectron() == 1
    and "Tutorial" not in getCurrentSceneName()
    and "PlayerSelect" != getCurrentSceneName()
    and "PlayerSwap" != getCurrentSceneName()
    and "GemShop" != getCurrentSceneName()
    and "PlayerSwap" != getCurrentSceneName():
    FirebaseStorage.areaCheck("Achieve" + round(e))
```

**Uses:** `Reg_ach_add_status`, `shout`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`, `SteamAchieve`  
