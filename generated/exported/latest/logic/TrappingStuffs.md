# TrappingStuffs

4 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BaseQTY](#baseqty)
- [CollectAllPCT](#collectallpct)
- [CollectAllPCTexp](#collectallpctexp)
- [MapNumToListNum](#mapnumtolistnum)

---

### BaseQTY

```python
cache.DNSM.TrappoLotHdn = 0
for index in range(10):
    cache.DNSM.TrappoLotHdn += max(0, save.QuestComplete["Lord_of_the_Hunt"
      + round(index + 2)])
return floor(
    10
    + (
        save.TowerInfo[6]
        + cache.DNSM.TrappoLotHdn
    )
    + cache.DNSM.AlchVials.CritterBASED
    + cache.DNSM.StarSigns.pctCritter
    + (
        TrappingStuffs("TrapMGbonus", 4)
        + TrappingStuffs("TrapMGbonus", 7)
    )
    + (
        cache.DNSM.BoxRewards["16c"]
        + Bubbastuff("BubbaRoG_Bonuses", 2, 0)
    ) / 10
    + Breeding("ShinyBonusS", "Nah", 23, -1)
    + min(20, FarmingStuffs("CropSCbonus", 6, 0))
    + Windwalker("CompassBonus", 42, 0)
)
```

**Uses:** `Breeding`, `Bubbastuff`, `FarmingStuffs`, `TrappingStuffs`, `Windwalker`  
**Reads:** `DNSM`, `QuestComplete`, `TowerInfo`  

### CollectAllPCT

```python
cache.DNSM.TrappingDNcm = 0
if Talent(1, 310 = EAGLE EYE) > 0:
    return max(
        50, Talent(1, 310 = EAGLE EYE)
        + cache.DNSM.AlchVials.TrapOvision
        + Windwalker("CompassBonus", 42, 0)
        + AtomCollider("AtomBonuses", 11, 0) * save.OptionsListAccount[363]
        + GetSetBonus("DEMENTIA_SET", "Bonus", 0, 0)
        + GamingStatType("PaletteBonus", 12, 0)
    )
for index in range(len(save.GetPlayersUsernames)):
    cache.DNSM.TrappingDNcm = max(
        50,
        max(
            cache.DNSM.TrappingDNcm, getbonus2(
                1, 310, index
            )
            + cache.DNSM.AlchVials.TrapOvision
            + Windwalker("CompassBonus", 42, 0)
            + AtomCollider("AtomBonuses", 11, 0) * save.OptionsListAccount[363]
            + GetSetBonus("DEMENTIA_SET", "Bonus", 0, 0)
            + GamingStatType("PaletteBonus", 12, 0)
        )
    )
return cache.DNSM.TrappingDNcm
```

**Uses:** `AtomCollider`, `GamingStatType`, `GetSetBonus`, `Talent`, `Windwalker`, `getbonus2`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `OptionsListAccount`  

### CollectAllPCTexp

```python
cache.DNSM.TrappingDNcm = 0
if min(Talent(2, 310 = EAGLE EYE), 99) > 0:
    return max(40, min(Talent(2, 310 = EAGLE EYE), 99))
for index in range(len(save.GetPlayersUsernames)):
    cache.DNSM.TrappingDNcm = max(
        40,
        max(
            cache.DNSM.TrappingDNcm,
            min(getbonus2(2, 310, index), 99)
        )
    )
return cache.DNSM.TrappingDNcm
```

**Uses:** `Talent`, `getbonus2`  
**Reads:** `DNSM`, `GetPlayersUsernames`  

### MapNumToListNum

**Inputs:** `t`

```python
cache.DNSM.TrappingDNcm = 0
for index in range(len(CustomLists.TrappingInfo)):
    if t == CustomLists.TrappingInfo[index][0]:
        cache.DNSM.TrappingDNcm = index
        break
return floor(cache.DNSM.TrappingDNcm)
```

**Reads:** `CustomLists`, `DNSM`  
