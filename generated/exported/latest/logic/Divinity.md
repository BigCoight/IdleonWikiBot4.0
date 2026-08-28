# Divinity

7 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BlessingMaxLV](#blessingmaxlv)
- [BlesssBonus](#blesssbonus)
- [Bonus_MAJOR](#bonus_major)
- [Bonus_Minor](#bonus_minor)
- [DivPerHr](#divperhr)
- [StyleLvReq](#stylelvreq)
- [W7divChosen](#w7divchosen)

---

### BlessingMaxLV

```
round(
    100
    + Thingies("CoralKidUpgBonus", 1, 0)
    + Minehead("BonusQTY", 9, 0)
    + Summoning("VaultUpgBonus", 76, 0)
)
```

**Uses:** `Minehead`, `Summoning`, `Thingies`  

### BlesssBonus

**Inputs:** `t`

```
if "Tutorial" in getCurrentSceneName() then 0 else if t == 2 then (s = max(1, SkillStats("AllEfficiencies")
  + pow((cache.DNSM.AlchBubbles.MinEff + cache.DNSM.AlchBubbles.ChopEff) / 100, 2)
  + pow((TotalStats("STR") + (TotalStats("AGI") + TotalStats("WIS"))) / 3, 0.5)
  / 7)
cache.DNSM.BlessyBunDN = s
save.Divinity[floor(28 + t)] * CustomLists.GodsInfo[floor(t)][14]
  * min(1.8, max(0.1, 4 * pow((cache.DNSM.BlessyBunDN + 10000)
  / max(10 * cache.DNSM.BlessyBunDN + 10, 1)
  * 0.01, 2)))) else save.Divinity[floor(28
  + t)] * CustomLists.GodsInfo[floor(t)][14]
  * (1 + 0.05 * Ninja("EmporiumBonus", 33, 0)
  * max(0, save.Divinity[25] - 10))
```

**Uses:** `Ninja`, `SkillStats`, `TotalStats`  
**Reads:** `CustomLists`, `DNSM`, `Divinity`  

**Follows on to:** [AllEfficiencies](SkillStats.md#allefficiencies)

### Bonus_MAJOR

**Inputs:** `t`, `i`

```
if ("Tutorial" in getCurrentSceneName()):
    return 0
if (Companions(0 = King Doot) == 1 or Holes("PocketDivOwned", i, 0) == 1 or Divinity("W7divChosen", 0, 0) == round(i) or ResearchStuff("Grid_Bonus", 173, 0) >= 1 and i == 2 or save.GemItemsPurchased[9] == 1 and i == 0):
    return 1
if (i == 6):
    return if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[87] == 1 then 1 else 0
if (i == 8):
    return if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[210] == 1 then 1 else 0
if (save.Divinity[floor(t + 12)] == -1):
    return 0
if (CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i):
    return 1
r = str(save.GetPlayersUsernames[floor(t)])
if save.PlayerDATABASE[r].SkillLevels[505] > 0:
    r = str(save.GetPlayersUsernames[floor(t)])
    s = CustomLists.GodsInfo[floor(s
      - 10 * floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505]
      / 10))][13] == i
else:
    s = false
return if s then (s = save.Divinity[25]
r = str(save.GetPlayersUsernames[floor(t)])
r = str(save.GetPlayersUsernames[floor(t)])
if s > save.PlayerDATABASE[r].SkillLevels[505] - 10
    * floor(save.PlayerDATABASE[r].SkillLevels[505] / 10):
    1
else:
    0) else 0
```

**Uses:** `Companions`, `Divinity`, `Holes`, `ResearchStuff`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `Divinity`, `GemItemsPurchased`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerDATABASE`  

**Engine residue:** `engine-behavior`, `engine-cast`

### Bonus_Minor

**Inputs:** `t` (read, then reused as a counter), `i`

```
if ("Tutorial" in getCurrentSceneName()):
    return 0
s = []
e = s
cache.DNSM.BminorDivQdl = s
for s in range(10):
    cache.DNSM.BminorDivQdl.push(CustomLists.GodsInfo[s][13])
if (t == -1):
    cache.DNSM.BminorDivQ = 0
    for s in range(12): # walks save.Divinity[12..23]
        if Companions(0 = King Doot) != 1 and Holes("PocketDivOwned", i, 0) != 1 and save.OptionsListAccount[425] != round(i
          + 1) or i != 3 and i != 5:
            if save.Divinity[s + 12] != -1 and CustomLists.GodsInfo[floor(save.Divinity[s
              + 12])][13] == i:
                cache.DNSM.BminorDivQ += Divinity(
                    "DivMinorBonus", s,
                    save.Divinity[s + 12]
                )
        elif s < len(save.GetPlayersUsernames):
            cache.DNSM.BminorDivQ += Divinity(
                "DivMinorBonus", s,
                cache.DNSM.BminorDivQdl.indexOf(i)
            )
    return cache.DNSM.BminorDivQ
return if Companions(0 = King Doot) == 1 or Holes("PocketDivOwned", i, 0) == 1 or ResearchStuff("Grid_Bonus", 173, 0) >= 1 and i == 2 or save.GemItemsPurchased[9] == 1 and i == 0 then Divinity("DivMinorBonus", t, cache.DNSM.BminorDivQdl.indexOf(i)) else if save.Divinity[floor(t
  + 12)] == -1 then 0 else if CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i then Divinity("DivMinorBonus", t, save.Divinity[floor(t + 12)]) else (e = save.PlayerDATABASE
r = str(save.GetPlayersUsernames[floor(t)])
if e[r].SkillLevels[505] > 0:
    r = str(save.GetPlayersUsernames[floor(t)])
    s = CustomLists.GodsInfo[floor(s
      - 10 * floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505]
      / 10))][13] == i
else:
    s = false
if s and (s = save.Divinity[25]
r = str(save.GetPlayersUsernames[floor(t)])
r = str(save.GetPlayersUsernames[floor(t)])
s > save.PlayerDATABASE[r].SkillLevels[505]
  - 10 * floor(save.PlayerDATABASE[r].SkillLevels[505] / 10)):
    r = str(save.GetPlayersUsernames[floor(t)])
    r = str(save.GetPlayersUsernames[floor(t)])
    Divinity(
        "DivMinorBonus", t,
        save.PlayerDATABASE[r].SkillLevels[505] - 10
        * floor(save.PlayerDATABASE[r].SkillLevels[505] / 10)
    )
else:
    0)
```

**Uses:** `Companions`, `Divinity`, `Holes`, `ResearchStuff`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Divinity`, `GemItemsPurchased`, `GetPlayersUsernames`, `OptionsListAccount`, `PlayerDATABASE`  

**Engine residue:** `index-search`

### DivPerHr

**Inputs:** `t`

```
if (t < len(save.GetPlayersUsernames)):
    if ("Divinity" == save.AFKtarget and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == t or save.Divinity[floor(t)] == 5):
        s = true
    else:
        s = "Divinity" == save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
    return if s or "Laboratory" == save.AFKtarget and Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 5) == 1 then 1 else (e = save.PlayerDATABASE
    if "Laboratory" != e[str(save.GetPlayersUsernames[floor(t)])].AFKtarget and save.Holes[11][29] != 1 and save.Holes[11][30] != 1 or save.Holes[11][29] != 4 and save.Holes[11][30] != 4 and Companions(0 = King Doot) != 1 and save.Divinity[round(t
      + 12)] != 4:
        0
    else:
        1)
return 0
```

**Uses:** `Companions`, `Divinity`, `indexOf`  
**Reads:** `AFKtarget`, `Divinity`, `GetPlayersUsernames`, `Holes`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`

### StyleLvReq

**Inputs:** `t`

```
round(5 * t + 5 * floor(t / 4) + 10 * floor(t / 5) + max(0, 15 * (t - 5)))
```

### W7divChosen

```
if save.OptionsListAccount[425] <= 0 then -1
    else CustomLists.GodsInfo[floor(max(0, save.OptionsListAccount[425] - 1))][13]
```

**Reads:** `CustomLists`, `OptionsListAccount`  
