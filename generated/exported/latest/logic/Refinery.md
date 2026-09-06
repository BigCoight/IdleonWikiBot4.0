# Refinery

7 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CapMulti](#capmulti)
- [CostsMulti](#costsmulti)
- [CycleInitialTime](#cycleinitialtime)
- [FuelCalc](#fuelcalc)
- [PowerCAP](#powercap)
- [PowerPerCycle](#powerpercycle)
- [RewardPct](#rewardpct)

---

### CapMulti

**Inputs:** `t`

```python
ceil(
    max(
        CustomLists.RANDOlist[18 = CapMulti][floor(min(t, len(CustomLists.RANDOlist[18 = CapMulti])
          - 2))], 25
    ) / 50
)
```

**Reads:** `CustomLists`  

### CostsMulti

**Inputs:** `t`

```python
if "SaltySpitoon" in save.DummyText2
    and save.Tasks[2][2][6] >= round(StringTools.replace(save.DummyText2, "SaltySpitoon_", "")) then floor(pow(t, 1.3)) else floor(pow(t, 1.5))
```

**Reads:** `DummyText2`, `Tasks`  

### CycleInitialTime

**Inputs:** `t`

```python
cache.DNSM.RefineSpdPCTdn = 0
if t == 2:
    cache.DNSM.RefineSpdPCTdn = cache.DNSM.MealBonusesS.PolyRefSpd + ResearchStuff(
        "Grid_Bonus", 48, 0
    )
return ceil(
    900 * pow(4, floor(t)) * pow(25, max(0, t - 1))
    / (
        (
            1
            + (
                cache.DNSM.AlchVials.RefSpd
                + SaltLick(2 = +{% Refinery Speed for all cycle types. I…)
                + cache.DNSM.FamBonusQTYs[24]
                + Labb("SigilBonus", "Blank", 10, 0)
                + StampBonus("RefinerySpd")
                + Breeding("ShinyBonusS", "Nah", 15, -1)
                + WorkbenchStuff("ConstMasteryBonus", 0, 0)
                + ArcadeBonus(25 = +{% Refinery Speed)
                + Summoning("VotingBonusz", 33, 0)
                + ResearchStuff("Grid_Bonus", 49, 0)
            ) / 100
        )
        * max(1, MainframeBonus(2))
        * (1 + Thingies("LegendPTS_bonus", 19, 0) / 100)
        * (1 + cache.DNSM.RefineSpdPCTdn / 100)
    )
)
```

**Uses:** `ArcadeBonus`, `Breeding`, `Labb`, `MainframeBonus`, `ResearchStuff`, `SaltLick`, `StampBonus`, `Summoning`, `Thingies`, `WorkbenchStuff`  
**Reads:** `DNSM`  

### FuelCalc

**Inputs:** `t`

```python
cache.DNSM.RefineDN0 = 0
cache.DNSM.RefineDN1 = 0
for index in range(6):
    if "Blank" != CustomLists.RefineryInfo[floor(t)][index]:
        if "Refinery" in str(CustomLists.RefineryInfo[floor(t)][index]):
            Engine.engine.gameAttributes.DummyText2 = "SaltySpitoon_" + round(t)
        s = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
        cache.DNSM.RefineDN1 = floor(
            s[str(CustomLists.RefineryInfo[floor(t)][index])]
            / max(
                0,
                Refinery(
                    "CostsMulti",
                    save.Refinery[floor(3 + t)][1]
                )
                * CustomLists.RefineryInfo[floor(t)][index + 6]
            )
        )
        Engine.engine.gameAttributes.DummyText2 = "no"
        if cache.DNSM.RefineDN1 < cache.DNSM.RefineDN0 or index == 0:
            cache.DNSM.RefineDN0 = cache.DNSM.RefineDN1
return cache.DNSM.RefineDN0
    * Refinery("CycleInitialTime", floor(t / 3))
```

**Uses:** `Refinery`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`, `Refinery`  

**Engine residue:** `engine-behavior`

### PowerCAP

**Inputs:** `t`

```python
max(
    CustomLists.RANDOlist[18 = CapMulti][floor(min(t, len(CustomLists.RANDOlist[18 = CapMulti])
      - 2))], 25
)
```

**Reads:** `CustomLists`  

### PowerPerCycle

**Inputs:** `t`

```python
floor(min(250000, pow(t, 1.3) * (1 + Companions(35 = Panda))))
```

**Uses:** `Companions`  

### RewardPct

**Inputs:** `t`

```python
floor(t)
```
