# StampBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [StampBonus](#stampbonus)

---

### StampBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
t = cache.DNSM
if cache.DNSM.StampBonuses_Map_Of_Val is not set:
    t = cache.DNSM
    t.StampBonuses_Map_Of_Val = new StringMap()
cache.DNSM.Stamp_TOTAL_bonus_of_type_X = 0
cache.DNSM.Sp_bn_l = "null"
t = cache.DNSM.StampBonuses_Map_Of_Val
if cache.DNSM.StampBonuses_Map_Of_Val[e] is set:
    t = cache.DNSM
    t.Stamp_TOTAL_bonus_of_type_X = cache.DNSM.StampBonuses_Map_Of_Val[e]
else:
    for s in range(3):
        if e in CustomLists.StampBonusIndex[s]:
            cache.DNSM.Stamp_bonuses_DRI = s
            t = cache.DNSM
            t.Sp_bn_l = str(save.Number2Letter[round(s + 1)]).toUpperCase()
            break
    if "null" != cache.DNSM.Sp_bn_l:
        for index in range(len(CustomLists.StampDescriptions[floor(cache.DNSM.Stamp_bonuses_DRI)])):
            t = save.ItemDefinitionsGET
            if e in str(t["Stamp" + str(cache.DNSM.Sp_bn_l) + round(index + 1)].desc_line1)
                and save.StampLevel[floor(cache.DNSM.Stamp_bonuses_DRI)][floor(index + 1000 * cache.DNSM.Stamp_bonuses_DRI - 1000 * floor((index + 1000 * cache.DNSM.Stamp_bonuses_DRI) / 1000))] > 0:
                cache.DNSM.StampExalted_double = 1
                if save.Number2Letter[floor((index + 1000 * cache.DNSM.Stamp_bonuses_DRI) / 1000)] + str(round(index + 1000 * cache.DNSM.Stamp_bonuses_DRI - 1000 * floor((index + 1000 * cache.DNSM.Stamp_bonuses_DRI) / 1000))) in save.Compass[4]:
                    t = cache.DNSM
                    t.StampExalted_double = 1 + Windwalker("StampDoubler", 0, 0) / 100
                t = cache.DNSM
                t.Stamp_TOTAL_bonus_of_type_X = cache.DNSM.Stamp_TOTAL_bonus_of_type_X
                  + cache.DNSM.StampExalted_double
                    * ArbitraryCode5Inputs(
                        str(StampDetails(index
                          + 1000 * cache.DNSM.Stamp_bonuses_DRI)[1]),
                        StampDetails(index + 1000 * cache.DNSM.Stamp_bonuses_DRI)[2],
                        StampDetails(index + 1000 * cache.DNSM.Stamp_bonuses_DRI)[3],
                        floor(StampOverLevel(index
                          + 1000 * cache.DNSM.Stamp_bonuses_DRI)), 0, 0
                    )
    if "Eff" in e:
        t = cache.DNSM
        t.Stamp_TOTAL_bonus_of_type_X = cache.DNSM.Stamp_TOTAL_bonus_of_type_X
            * max(Talent(1, 625 = TOILET PAPER POSTAGE), 1)
    if MainframeBonus(7) == 2 and cache.DNSM.Stamp_bonuses_DRI < 2:
        t = cache.DNSM
        t.Stamp_TOTAL_bonus_of_type_X = 2 * cache.DNSM.Stamp_TOTAL_bonus_of_type_X
    if not ("BaseDmg" != e and "BaseHP" != e and "BaseAcc" != e and "BaseDef" != e):
        t = cache.DNSM
        t.Stamp_TOTAL_bonus_of_type_X = cache.DNSM.Stamp_TOTAL_bonus_of_type_X
            * (1 + Summoning("VaultUpgBonus", 16, 0) / 100)
    if cache.DNSM.Stamp_bonuses_DRI < 2:
        t = cache.DNSM
        t.Stamp_TOTAL_bonus_of_type_X = cache.DNSM.Stamp_TOTAL_bonus_of_type_X
            * (1 + Ninja("PristineBon", 17, 0) / 100)
    t = cache.DNSM.StampBonuses_Map_Of_Val
    t[e] = cache.DNSM.Stamp_TOTAL_bonus_of_type_X
return cache.DNSM.Stamp_TOTAL_bonus_of_type_X
```

**Uses:** `ArbitraryCode5Inputs`, `MainframeBonus`, `Ninja`, `StampDetails`, `StampOverLevel`, `Summoning`, `Talent`, `Windwalker`, `toUpperCase`  
**Reads:** `Compass`, `CustomLists`, `DNSM`, `DummyNumbersStatManager`, `ItemDefinitionsGET`, `Number2Letter`, `StampLevel`  
