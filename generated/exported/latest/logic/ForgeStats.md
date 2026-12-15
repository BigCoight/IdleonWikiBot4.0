# ForgeStats

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ForgeStats](#forgestats)

---

### ForgeStats

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if e == 0:
    return save.FurnaceLevels[0]
elif e == 1:
    return if Holes("CosmoBonusQTY", 2, 1)
        * (
            20
            + ArbitraryCode5Inputs(
                "add", 10, 10,
                round(save.FurnaceLevels[1]), 0, 0
            )
            + Stuff2("ResFund_BonTOT", 0, 5)
        )
        * (
            1
            + (
                ArcadeBonus(26 = +{% Forge Capacity) + 30
                * RunCodeOfTypeXforThingY("CardLv", "Godshard")
            ) / 100
        )
        * (1 + StampBonus("ForgeCap") / 100)
        * (
            1
            + (
                GetBribeBonus("35" = Forge Cap Smuggling)
                + Summoning("VaultUpgBonus", 26, 0)
            ) / 100
        )
        * (
            1
            + (
                50
                * AchieveStatus(281 = Vitamin D-licious) + 25
                * RiftStuff("RiftSkillBonus,1", 1)
            ) / 100
        ) > 2000000000 then 2000000000
        else Holes("CosmoBonusQTY", 2, 1)
        * (
            20
            + ArbitraryCode5Inputs(
                "add", 10, 10,
                round(save.FurnaceLevels[1]), 0, 0
            )
            + Stuff2("ResFund_BonTOT", 0, 5)
        )
        * (
            1
            + (
                ArcadeBonus(26 = +{% Forge Capacity) + 30
                * RunCodeOfTypeXforThingY("CardLv", "Godshard")
            ) / 100
        )
        * (1 + StampBonus("ForgeCap") / 100)
        * (
            1
            + (
                GetBribeBonus("35" = Forge Cap Smuggling)
                + Summoning("VaultUpgBonus", 26, 0)
            ) / 100
        )
        * (
            1
            + (
                50
                * AchieveStatus(281 = Vitamin D-licious) + 25
                * RiftStuff("RiftSkillBonus,1", 1)
            ) / 100
        )
elif e == 2:
    return (
        100
        + 5 * save.FurnaceLevels[2]
        + 30 * RunCodeOfTypeXforThingY("CardLv", "Godshard")
        + Stuff2("ResFund_BonTOT", 0, 4)
    )
        * (1 + MenagerieStuff("BoostQTY", 11, 0) / 100)
elif e == 3:
    return save.FurnaceLevels[3]
elif e == 4:
    return save.FurnaceLevels[4]
elif e == 5:
    return 2 * save.FurnaceLevels[5]
else:
    return 1
```

**Uses:** `AchieveStatus`, `ArbitraryCode5Inputs`, `ArcadeBonus`, `GetBribeBonus`, `Holes`, `MenagerieStuff`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `StampBonus`, `Stuff2`, `Summoning`  
**Reads:** `FurnaceLevels`  
