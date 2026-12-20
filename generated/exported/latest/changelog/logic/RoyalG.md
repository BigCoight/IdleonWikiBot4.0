# RoyalG

1.26 → 1.27. *2 changed.*

### `BarExpRate_Base`

- **Added** a branch for `RoyalG("ArmoryUpgBonus", 77, 0) >= 1 and t == save.RoyalG[3][7]`: `cache.DNSM.rBarXPdn *= (1 + RoyalG("ArmoryUpgBonus", 77, 0) / 100)`
  <br>`cache.DNSM.rBarXPdn *= (1 + RoyalG("ArmoryUpgBonus", 77, 0) / 100)`
- **Removed** a branch for `Spelunk("ShopUpgBonus", 77, 0) >= 1 and t == save.RoyalG[3][7]`: `cache.DNSM.rBarXPdn *= (1 + Spelunk("ShopUpgBonus", 77, 0) / 100)`
  <br>`cache.DNSM.rBarXPdn *= (1 + Spelunk("ShopUpgBonus", 77, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.rBarXPdn = 1 + Thingies(&quot;OrbletMarketBonus&quot;, 6, 0) / 100
if t == 4:
    cache.DNSM.rBarXPdn *= (1 + Spelunk(&quot;ShopUpgBonus&quot;, 65, 0) / 100)
if <i>RoyalG</i>(<i>&quot;ArmoryUpgBonus&quot;</i>, 77, 0) &gt;= 1
    and t == save.RoyalG[3][7]:
    cache.DNSM.rBarXPdn *= (1 + <i>RoyalG</i>(<i>&quot;ArmoryUpgBonus&quot;</i>, 77, 0) / 100)
return (1 + RoyalG(&quot;UnitSpecEffect&quot;, [&quot;1&quot;, &quot;3&quot;, &quot;5&quot;, &quot;6&quot;, &quot;7&quot;][floor(t)], 0) / 100)
    * cache.DNSM.rBarXPdn
</pre>

</details>

### `KingdomEnabled`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return if save.CharacterClass <i>!=</i> 16
    <b>or isShiftDown()</b> then <b>0 else</b> 1<s>else 0</s>
</pre>

</details>
