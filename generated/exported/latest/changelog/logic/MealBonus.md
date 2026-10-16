# MealBonus

1.22 → 1.23. *1 changed.*

### `MealBonus`

- **Removed** `t = cache.DNSM`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber4  ->  save.DummyNumber4`

<details><summary>the whole rule</summary>

<pre>
<s>t = cache.DNSM</s>
if cache.DNSM.MealBonusesS is not set:
    <i>save.DummyNumber4</i> = TalentCalc(-6)
return cache.DNSM.MealBonusesS[e]
</pre>

</details>
