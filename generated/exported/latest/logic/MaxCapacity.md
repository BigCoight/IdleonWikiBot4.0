# MaxCapacity

12 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllCapBASE](#allcapbase)
- [AllCapBonuses](#allcapbonuses)
- [bCraft](#bcraft)
- [bCraftOtherPlayer](#bcraftotherplayer)
- [cFood](#cfood)
- [dBugs](#dbugs)
- [dCritters](#dcritters)
- [dFish](#dfish)
- [dSouls](#dsouls)
- [dStatueStone](#dstatuestone)
- [fillerz](#fillerz)
- [HardCappy](#hardcappy)

---

### AllCapBASE

```python
Summoning("VaultUpgBonus", 11, 0) + 1000
    * (
        save.BundlesReceived.bon_w
        + save.BundlesReceived.bon_x
        + save.BundlesReceived.bon_y
    )
```

**Uses:** `Summoning`  
**Reads:** `BundlesReceived`  

### AllCapBonuses

```python
(
    1
    + (
        GuildBonuses(2 = Rucksack)
        + Talent(1, 634 = TELEKINETIC STORAGE)
    ) / 100
)
    * (1 + Companions(18 = Gigafrog) / 100)
    * (1 + Shrine(3 = Pantheon Shrine) / 100)
    * max(1 - prayersReal(4, 1) / 100, 0.4)
    * (
        1
        + (
            prayersReal(12, 0)
            + GetBribeBonus("23" = Bottomless Bags)
            + 30 * CompLV2(2)
        ) / 100
    )
```

**Uses:** `CompLV2`, `Companions`, `GetBribeBonus`, `GuildBonuses`, `Shrine`, `Talent`, `prayersReal`  

### bCraft

```python
floor(min(MaxCapacity("HardCappy"), (MaxCapacity("AllCapBASE")
  + save.MaxCarryCap.bCraft) * (1
  + StampBonus("MatCap") / 100) * (1
  + 25 * save.GemItemsPurchased[58]
  / 100) * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap)
  / 100) * (1 + Talent(1, 78 = EXTRA BAGS)
  / 100) * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`, `Talent`  
**Reads:** `DNSM`, `GemItemsPurchased`, `MaxCarryCap`  

**Follows on to:** [AllCapBASE](#allcapbase), [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### bCraftOtherPlayer

```python
floor(min(MaxCapacity("HardCappy"), save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].MaxCarryCap.bCraft
  * (1 + StampBonus("MatCap") / 100)
  * (1 + 25 * save.GemItemsPurchased[58] / 100)
  * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap) / 100)
  * (1 + getbonus2(1, 78, save.OptionsListAccount[185]) / 100)
  * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`, `getbonus2`  
**Reads:** `DNSM`, `GemItemsPurchased`, `GetPlayersUsernames`, `OptionsListAccount`, `PlayerDATABASE`  

**Follows on to:** [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### cFood

```python
floor(min(MaxCapacity("HardCappy"), (MaxCapacity("AllCapBASE") + save.MaxCarryCap.Foods)
  * (1 + 25 * save.GemItemsPurchased[58] / 100)
  * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap) / 100)
  * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`, `MaxCarryCap`  

**Follows on to:** [AllCapBASE](#allcapbase), [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### dBugs

```python
floor(min(MaxCapacity("HardCappy"), (MaxCapacity("AllCapBASE") + save.MaxCarryCap.Bugs)
  * (1 + 25 * save.GemItemsPurchased[58] / 100)
  * (1 + StampBonus("CatchCap") / 100)
  * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap) / 100)
  * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`, `MaxCarryCap`  

**Follows on to:** [AllCapBASE](#allcapbase), [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### dCritters

```python
floor(min(MaxCapacity("HardCappy"), (MaxCapacity("AllCapBASE")
  + save.MaxCarryCap.Critters) * (1
  + 25 * save.GemItemsPurchased[58]
  / 100) * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap)
  / 100) * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`, `MaxCarryCap`  

**Follows on to:** [AllCapBASE](#allcapbase), [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### dFish

```python
floor(min(MaxCapacity("HardCappy"), (MaxCapacity("AllCapBASE")
  + save.MaxCarryCap.Fishing) * (1
  + 25 * save.GemItemsPurchased[58]
  / 100) * (1 + StampBonus("FishCap")
  / 100) * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap)
  / 100) * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`, `MaxCarryCap`  

**Follows on to:** [AllCapBASE](#allcapbase), [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### dSouls

```python
floor(min(MaxCapacity("HardCappy"), (MaxCapacity("AllCapBASE") + save.MaxCarryCap.Souls)
  * (1 + 25 * save.GemItemsPurchased[58] / 100)
  * (1 + (StampBonus("AllCarryCap") + cache.DNSM.StarSigns.CarryCap) / 100)
  * MaxCapacity("AllCapBonuses")))
```

**Uses:** `MaxCapacity`, `StampBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`, `MaxCarryCap`  

**Follows on to:** [AllCapBASE](#allcapbase), [AllCapBonuses](#allcapbonuses), [HardCappy](#hardcappy)

### dStatueStone

```python
999999999
```

### fillerz

```python
save.MaxCarryCap.fillerz
```

**Reads:** `MaxCarryCap`  

### HardCappy

```python
2050000000
```
