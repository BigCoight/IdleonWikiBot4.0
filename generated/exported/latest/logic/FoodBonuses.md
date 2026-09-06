# FoodBonuses

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [HealthEffectBonus](#healtheffectbonus)

---

### HealthEffectBonus

```python
if Dungon() != -1
    then DungeonStat("FOODHP")
    else GoldFoodBonuses("HealthFoods")
      + (cache.DNSM.BoxRewards.HealthFoodEffect
      + (ArbitraryCode("StatueBonusGiven3")
      + (EtcBonus("9" = % FOOD EFFECT)
      + (StampBonus("HFood") + (cache.DNSM.StarSigns.FoodEffect + CardSetBonuses(0 = {% EXP if below Lv 50, "1"))))))
      / 100
```

**Uses:** `ArbitraryCode`, `CardSetBonuses`, `DungeonStat`, `Dungon`, `EtcBonus`, `GoldFoodBonuses`, `StampBonus`  
**Reads:** `DNSM`  
