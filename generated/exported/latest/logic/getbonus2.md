# getbonus2

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [getbonus2](#getbonus2)

---

### getbonus2

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter), `t`, `i` (read, then reused as a counter)

```python
TalentDescriptions_entry3 = CustomLists.TalentDescriptions[floor(t)][1][round(3
  * round(e - 1))]
TalentDescriptions_entry2 = CustomLists.TalentDescriptions[floor(t)][1][round(1
  + 3 * round(e - 1))]
TalentDescriptions_entry = str(CustomLists.TalentDescriptions[floor(t)][1][round(2
  + 3 * round(e - 1))])
if i == -1:
    cache.DNSM.GurtBonuzzDN = 0
    cache.DNSM.GurtBonuzzDN2 = 0
    for s in range(len(save.PlayerDATABASE)):
        if t >= 100:
            r = save.PlayerDATABASE
            o = r[str(save.GetPlayersUsernames[s])].SkillLevels[floor(t)] > 0
        else:
            o = false
        if o:
            o = cache.DNSM
            r = TalentDescriptions_entry
            temp = TalentDescriptions_entry3
            s = ArbitraryCode5Inputs(
                r, temp, TalentDescriptions_entry2,
                save.PlayerDATABASE[str(save.GetPlayersUsernames[s])].SkillLevels[floor(t)]
                + RunCodeOfTypeXforThingY("AllTalentLVz", t + ("|" + s)), 0, 0
            )
            o.GurtBonuzzDN2 = s
        else:
            o = cache.DNSM
            r = TalentDescriptions_entry
            temp = TalentDescriptions_entry3
            s = str(save.GetPlayersUsernames[s])
            o.GurtBonuzzDN2 = ArbitraryCode5Inputs(
                r, temp, TalentDescriptions_entry2,
                save.PlayerDATABASE[s].SkillLevels[floor(t)], 0, 0
            )
        if cache.DNSM.GurtBonuzzDN2 > cache.DNSM.GurtBonuzzDN:
            s = cache.DNSM
            s.GurtBonuzzDN = cache.DNSM.GurtBonuzzDN2
    return cache.DNSM.GurtBonuzzDN
o = TalentDescriptions_entry
n = TalentDescriptions_entry3
r = save.PlayerDATABASE
return ArbitraryCode5Inputs(
    o, n, TalentDescriptions_entry2,
    r[str(save.GetPlayersUsernames[floor(i)])].SkillLevels[floor(t)], 0, 0
)
```

**Uses:** `ArbitraryCode5Inputs`, `RunCodeOfTypeXforThingY`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`  
