# CookingR

11 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CookingFIRE](#cookingfire)
- [CookingFireREQ](#cookingfirereq)
- [CookingFireREQlv](#cookingfirereqlv)
- [CookingLUCK](#cookingluck)
- [CookingMealBonusMultioo](#cookingmealbonusmultioo)
- [CookingReqToCook](#cookingreqtocook)
- [CookingSPEED](#cookingspeed)
- [CookingUpgSpiceCostQty](#cookingupgspicecostqty)
- [CookingUpgSpiceCostType](#cookingupgspicecosttype)
- [PossibleRecipes](#possiblerecipes)
- [PossibleRecipes2](#possiblerecipes2)

---

### CookingFIRE

**Inputs:** `t`

```
cache.DNSM.CookinzzDN1 = 0
if save.GemItemsPurchased[120] > t:
    cache.DNSM.CookinzzDN1 = 1
return 5
    * (1 + cache.DNSM.CookinzzDN1)
    * (1 + Summoning("VotingBonusz", 13, 0) / 100)
    * max(1, cache.DNSM.AlchBubbles.MealSpdz)
    * max(1, AtomCollider("AtomBonuses", 8, 0))
    * (1 + GamingStatType("MSA_Bonus", 1, 0) / 100)
    * (1 + save.Cooking[floor(t)][7] / 10)
    * (1 + cache.DNSM.AlchVials.RecCook / 100)
    * (1 + StampBonus("RecipeCook") / 100)
    * (1 + MealBonus("Rcook") / 100)
    * (1 + min(6 * RunCodeOfTypeXforThingY("CardLv", "Boss4A"), 50) / 100)
    * (
        1
        + MealBonus("KitchenEff")
        * floor(
            (
                save.Cooking[floor(t)][6]
                + save.Cooking[floor(t)][7]
                + save.Cooking[floor(t)][8]
            ) / 10
        ) / 100
    )
```

**Uses:** `AtomCollider`, `GamingStatType`, `MealBonus`, `RunCodeOfTypeXforThingY`, `StampBonus`, `Summoning`  
**Reads:** `Cooking`, `DNSM`, `GemItemsPurchased`  

### CookingFireREQ

**Inputs:** `t`

```
cache.DNSM.CookinPossibleRecps = CookingR("PossibleRecipes2", t, 0)
cache.DNSM.CookinPossibleRecps = cache.DNSM.CookinPossibleRecps2
cache.DNSM.CookinPossibleRecpsDN1 = cache.DNSM.CookinPossibleRecps[
    len(cache.DNSM.CookinPossibleRecps) - 1
]
return 2
    * CustomLists.MealINFO[floor(min(66, cache.DNSM.CookinPossibleRecpsDN1))][1]
    * pow(25, max(0, cache.DNSM.CookinPossibleRecpsDN1 - 66))
```

**Uses:** `CookingR`  
**Reads:** `CustomLists`, `DNSM`  

### CookingFireREQlv

**Inputs:** `t`

```
s = cache.DNSM
s.CookinPossibleRecpsDN1 = CookingR("CookingFireREQ", t, 0)
e = 0
cache.DNSM.CookinPossibleRecpsDN2 = 0
while e < 100
    and (e++, save.Cooking[floor(t)][10] >= cache.DNSM.CookinPossibleRecpsDN1):
    s = cache.DNSM
    s.CookinPossibleRecpsDN1 = cache.DNSM.CookinPossibleRecpsDN1
        * CookingR("CookingFireREQlvMULTI", 0, 0)
    cache.DNSM.CookinPossibleRecpsDN2 += 1
return cache.DNSM.CookinPossibleRecpsDN2
```

**Uses:** `CookingR`  
**Reads:** `Cooking`, `DNSM`  

**Engine residue:** `post-increment`, `uncounted-loop`

### CookingLUCK

**Inputs:** `t`

```
1 + pow(5 * save.Cooking[floor(t)][8], 0.85) / 100
```

**Reads:** `Cooking`  

### CookingMealBonusMultioo

```
(
    1
    + (
        MainframeBonus(116)
        + Breeding("ShinyBonusS", "Nah", 20, -1)
    ) / 100
)
    * (1 + Summoning("WinBonus", 26, 0) / 100)
    * (1 + 25 * Companions(162 = Wickerlight Spirit) / 100)
```

**Uses:** `Breeding`, `Companions`, `MainframeBonus`, `Summoning`  

### CookingReqToCook

**Inputs:** `t`

```
CustomLists.MealINFO[floor(t)][1]
```

**Reads:** `CustomLists`  

### CookingSPEED

**Inputs:** `t`

```
cache.DNSM.CookinzzDN1 = 0
if save.GemItemsPurchased[120] > t:
    cache.DNSM.CookinzzDN1 = 2
return 10
    * (1 + TalentCalc(59 = BLOOD MARROW) / 100)
    * max(1, FarmingStuffs("CropSCbonus", 3, 0))
    * max(1, TalentEnh(146 = APOCALYPSE CHOW))
    * (1 + Summoning("EventShopOwned", 53, 0))
    * (1 + cache.DNSM.CookinzzDN1)
    * (1 + Summoning("VotingBonusz", 13, 0) / 100)
    * (1 + Summoning("VaultUpgBonus", 54, 0) / 100)
    * (
        1
        + MealBonus("zMealFarm")
        * ceil((save.Lv0[16] + 1) / 50) / 100
    )
    * max(1, cache.DNSM.AlchBubbles.MealSpdz)
    * max(1, AtomCollider("AtomBonuses", 8, 0))
    * (1 + GamingStatType("MSA_Bonus", 1, 0) / 100)
    * (1 + save.Cooking[floor(t)][6] / 10)
    * (1 + Sailing("ArtifactBonus", 13, 0) / 100)
    * (1 + Minehead("Button_Bonuses", 7, 0) / 100)
    * (1 + ArcadeBonus(28 = +{% Cook SPD multi) / 100)
    * (1 + cache.DNSM.AlchVials["6turtle"] / 100)
    * (1 + cache.DNSM.AlchVials.MealCook / 100)
    * (
        1
        + (
            StampBonus("MealCook")
            + max(0, MainframeBonus(114))
        ) / 100
    )
    * (1 + MealBonus("Mcook") / 100)
    * (1 + cache.DNSM.StarSigns[58] / 100)
    * (1 + Summoning("WinBonus", 15, 0) / 100)
    * (1 + Holes("MonumentROGbonuses", 0, 2) / 100)
    * max(1, Holes("B_UPG", 56, 0))
    * (1 + 5 * RunCodeOfTypeXforThingY("CardLv", "w6c1") / 100)
    * (1 + Holes("LampBonuses", 0, 0) / 100)
    * (1 + cache.DNSM.AlchVials["6CookSpd"] / 100)
    * max(1, MainframeBonus(100))
    * (
        1
        + min(
            6
            * RunCodeOfTypeXforThingY("CardLv", "Boss4A")
            + (
                20
                * AchieveStatus(225 = Le Pretzel Bleu) + 10
                * AchieveStatus(224 = Cabbage Patch)
            ), 100
        ) / 100
    )
    * (
        1
        + MealBonus("KitchenEff")
        * floor(
            (
                save.Cooking[floor(t)][6]
                + save.Cooking[floor(t)][7]
                + save.Cooking[floor(t)][8]
            ) / 10
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `AtomCollider`, `FarmingStuffs`, `GamingStatType`, `Holes`, `MainframeBonus`, `MealBonus`, `Minehead`, `RunCodeOfTypeXforThingY`, `Sailing`, `StampBonus`, `Summoning`, `TalentCalc`, `TalentEnh`  
**Reads:** `Cooking`, `DNSM`, `GemItemsPurchased`, `Lv0`  

### CookingUpgSpiceCostQty

**Inputs:** `t`, `i`

```
cache.DNSM.CookinzzDN1 = 0
if save.GemItemsPurchased[120] > t:
    cache.DNSM.CookinzzDN1 = 40
return 1 + 1
    / (
        (
            1
            + (
                cache.DNSM.AlchVials.Kcosts
                + Labb("SigilBonus", "Blank", 18, 0)
            ) / 100
        )
        * (1 + 30 * RandomEvent("FractalIslandBonus", 2, 999) / 100)
        * (1 + MealBonus("KitchC") / 100)
        * (1 + cache.DNSM.CookinzzDN1 / 100)
        * (1 + 0.5 * Breeding("PetArenaBonus", "0", 7, 0))
    )
    * (
        save.Cooking[floor(t)][floor(6 + i)] + 1
        + floor(max(0, save.Cooking[floor(t)][floor(6 + i)] - 10) / 2)
        + pow(max(0, save.Cooking[floor(t)][floor(6 + i)] - 30), 1.2)
    )
    * pow(1.02, max(0, save.Cooking[floor(t)][floor(6 + i)] - 60))
```

**Uses:** `Breeding`, `Labb`, `MealBonus`, `RandomEvent`  
**Reads:** `Cooking`, `DNSM`, `GemItemsPurchased`  

### CookingUpgSpiceCostType

**Inputs:** `t`, `i`

```
floor(2 * t + i)
```

### PossibleRecipes

```
CookingR(
    "PossibleRecipes2",
    save.PixelHelperActor[21].ActorEvents_510._GenINFO[62], 0
)
```

**Uses:** `CookingR`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### PossibleRecipes2

**Inputs:** `t` (read, then reused as a counter)

```
s = cache.DNSM
r = []
s.CookinPossibleRecps = r
if t != -1:
    for i in range(4):
        s = cache.DNSM
        s.CookinPossibleRecpsDN1 = save.Cooking[floor(t)][2 + i]
        if cache.DNSM.CookinPossibleRecpsDN1 != -1:
            cache.DNSM.CookinPossibleRecps.push(CustomLists.RANDOlist[49 = PossibleRecipes2][floor(cache.DNSM.CookinPossibleRecpsDN1)])
    cache.DNSM.CookinPossibleRecpsDN1 = 0
    cache.DNSM.CookinPossibleRecpsDN3 = 0
    for i in range(4):
        s = cache.DNSM
        s.CookinPossibleRecpsDN1 = cache.DNSM.CookinPossibleRecpsDN1 + max(
            0,
            save.Cooking[floor(t)][2 + i]
        )
        if save.Cooking[floor(t)][2 + i] != -1:
            i = cache.DNSM
            i.CookinPossibleRecpsDN3 = cache.DNSM.CookinPossibleRecpsDN3 + 1
    if cache.DNSM.CookinPossibleRecpsDN1 < 71:
        s = cache.DNSM
        r = min(55, cache.DNSM.CookinPossibleRecpsDN1)
    elif cache.DNSM.CookinPossibleRecpsDN1 < 87:
        s = cache.DNSM
        r = min(65, round(cache.DNSM.CookinPossibleRecpsDN1 - 14))
    else:
        s = cache.DNSM
        r = round(cache.DNSM.CookinPossibleRecpsDN1 - 22)
    s.CookinPossibleRecpsDN1 = r
    if cache.DNSM.CookinPossibleRecpsDN1 > 0.5:
        s = cache.DNSM
        s.CookinPossibleRecpsDN2 = min(cache.DNSM.CookinPossibleRecpsDN3, 3)
        for index in range(floor(cache.DNSM.CookinPossibleRecpsDN2)):
            if not (round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))) in cache.DNSM.CookinPossibleRecps
                or str(round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2)))))) in CustomLists.RANDOlist[49 = PossibleRecipes2]):
                if round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))) < 74:
                    cache.DNSM.CookinPossibleRecps.push(round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))))
r = []
s = cache.DNSM
cache.DNSM.CookinPossibleRecps2 = r
e = 0
while e < len(cache.DNSM.CookinPossibleRecps):
    e += 1
    cache.DNSM.CookinPossibleRecpsDN1 = 99999
    i = 0
    s = cache.DNSM.CookinPossibleRecps
    while i < len(s):
        r = s[i]
        i += 1
        if r < cache.DNSM.CookinPossibleRecpsDN1
            and r not in cache.DNSM.CookinPossibleRecps2:
            cache.DNSM.CookinPossibleRecpsDN1 = r
    cache.DNSM.CookinPossibleRecps2.push(cache.DNSM.CookinPossibleRecpsDN1)
save.PixelHelperActor[21].ActorEvents_510._GenINFO[69] = cache.DNSM.CookinPossibleRecps2
return 0
```

**Uses:** `push`  
**Reads:** `Cooking`, `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `uncounted-loop`
