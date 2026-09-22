# MealBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MealBonus](#mealbonus)

---

### MealBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
t = cache.DNSM
if cache.DNSM.MealBonusesS is not set:
    Engine.engine.gameAttributes.DummyNumber4 = TalentCalc(-6)
return cache.DNSM.MealBonusesS[e]
```

**Uses:** `TalentCalc`  
**Reads:** `DNSM`  
