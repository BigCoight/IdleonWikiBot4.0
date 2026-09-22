# RoyalG

1.21 → 1.22. *9 changed.*

### `ArmoryUpgCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return if save.RoyalG[2][46] &lt; 3
    and CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)] == 46
    or save.RoyalG[2][58] &lt; 1
    and CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)] == 58
    then if CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)] == 46 then 2 else 3 else 25
    * Summoning(&quot;AllMasterclassCostRedux&quot;, 0, 0) * pow(1.24, t) * (3 + 5 * t)
    <b>* (</b>
        <b>1</b>
        <b>/ (</b>
            <b>1</b>
            <b>+ (</b>
                <b>max(0, ceil((5 - CustomLists.Research[43 = ArmoryUpgradeOrder].indexOf(str(t))) / 5))</b>
                <b>* JellyOperation(&quot;RoG_BonusQTY&quot;, 11, 0)</b>
                <b>+ max(0, ceil((10 - CustomLists.Research[43 = ArmoryUpgradeOrder].indexOf(str(t))) / 10))</b>
                <b>* JellyOperation(&quot;RoG_BonusQTY&quot;, 26, 0)</b>
            <b>) / 100</b>
        <b>)</b>
    <b>)</b>
    * CustomLists.ArmoryUpg[floor(CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)])][1]
    * pow(
        CustomLists.ArmoryUpg[floor(CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)])][2],
        save.RoyalG[2][round(CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)])]
    )
</pre>

</details>

### `BarExpRate`

- **Added** JellyOperation("RoG_BonusQTY", 1, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 1, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.rBarXPdn2 = 1
if len(save.RoyalMaps[floor(i)]) &gt; 3:
    cache.DNSM.rBarXPdn2 += RoyalG(&quot;OutpostLV_Bonuses&quot;, 2, 0)
        * save.RoyalMaps[floor(i)][2] / 100
    if save.RoyalMaps[floor(i)][12] &gt;= 1:
        cache.DNSM.rBarXPdn2 = 2 * cache.DNSM.rBarXPdn2
return RoyalG(&quot;BarExpRate_Base&quot;, t, 1)
    * cache.DNSM.rBarXPdn2
    * (1 + 200 * RoyalG(&quot;isMapPurified&quot;, t, 0) / 100)
    * (
        1
        + RoyalG(&quot;OutpostEXPrank&quot;, i, 1)
        * RoyalG(&quot;ArmoryUpgBonus&quot;, 72, 0) / 100
    )
    * (
        1
        + RoyalG(&quot;SupportEXP&quot;, 0, 0)
        * RoyalG(&quot;TotalSupports&quot;, i, 0) / 100
    )
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 1, 0) / 100)</b>
</pre>

</details>

### `OutpostEXPformula`

- **Retuned** a constant, 1.6 becomes 1.8
  <br>`1.6  ->  1.8`

<details><summary>the whole rule</summary>

<pre>
return if i == 4 then 100000 * pow(10, t) else if i == 2 then (50 + 50 * t) * pow(<i>1.8</i>, t) else (10 + 5 * t) * pow(1.3, t)
</pre>

</details>

### `OutpostPTSleft`

- **Added** JellyOperation("RoG_BonusQTY", "3 15 32 43 48 52 61 61".split(" ")[floor(min(7, round(floor(t / 50))))], 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", "3 15 32 43 48 52 61 61".split(" ")[floor(min(7, round(floor(t / 50))))], 0)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.rArmoryPTS = 0
if len(save.RoyalMaps[floor(t)]) &gt; 3:
    cache.DNSM.rArmoryPTS = 2 <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, &quot;3 15 32 43 48 52 61 61&quot;.split(&quot; &quot;)[floor(min(7, round(floor(t / 50))))], 0)</b> + (RoyalG(&quot;ArmoryUpgBonus&quot;, round(9 + floor(t / 50)), 0) + RoyalG(&quot;OutpostEXPrank&quot;, t, 0))
    if RoyalG(&quot;ArmoryUpgBonus&quot;, 71, 0) &gt;= 1:
        cache.DNSM.rArmoryPTS += floor(
            RoyalG(&quot;OutpostEXPrank&quot;, t, 0)
            / (11 - RoyalG(&quot;ArmoryUpgBonus&quot;, 71, 0))
        )
    if save.RoyalMaps[floor(t)][12] &gt;= 1:
        cache.DNSM.rArmoryPTS += 10
    cache.DNSM.rArmoryPTS = round(
        cache.DNSM.rArmoryPTS
        - save.RoyalMaps[floor(t)][0]
        * RoyalG(&quot;OutpostCost&quot;, t, 0)
    )
    cache.DNSM.rArmoryPTS = round(
        cache.DNSM.rArmoryPTS
        - save.RoyalMaps[floor(t)][1]
        * RoyalG(&quot;OutpostCost&quot;, t, 1)
    )
    cache.DNSM.rArmoryPTS = round(
        cache.DNSM.rArmoryPTS
        - save.RoyalMaps[floor(t)][2]
        * RoyalG(&quot;OutpostCost&quot;, t, 2)
    )
return cache.DNSM.rArmoryPTS
</pre>

</details>

### `ParchmentDrop`

- **Added** JellyOperation("RoG_BonusQTY", 40, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 40, 0)`

<details><summary>the whole rule</summary>

<pre>
return if RoyalG(&quot;ArmoryUpgBonus&quot;, 37, 0) &gt;= 1 then 0.001
    * (
        1
        + (
            RoyalG(&quot;ArmoryUpgBonus&quot;, 38, 0)
            + Thingies(&quot;OrbletMarketBonus&quot;, 9, 0)
            + Companions(172 = Imperial Ogre)
            <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 40, 0)</b>
        ) / 100
    ) else 0.001
</pre>

</details>

### `PassiveUnitsz`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if i == 0:
    return <i>ceil</i>(max(0, RoyalG(&quot;OutpostEXPrank&quot;, t, 2)) / 4) + min(1, save.RoyalMaps[floor(t)][12])
elif i == 1:
    return <i>ceil</i>(max(0, RoyalG(&quot;OutpostEXPrank&quot;, t, 2) - 1) / 4)
elif i == 2:
    return <i>ceil</i>(max(0, RoyalG(&quot;OutpostEXPrank&quot;, t, 2) - 2) / 4)
elif i == 3:
    return <i>ceil</i>(max(0, RoyalG(&quot;OutpostEXPrank&quot;, t, 2) - 3) / 4)
else:
    return 0
</pre>

</details>

### `RI_chance`

- **Added** `+ JellyOperation("RoG_BonusQTY", 56, 0) / 1000`

<details><summary>the whole rule</summary>

<pre>
return Talent(1, 229 = REGAL INTERVENTION) / 100
    * (1 + Thingies(&quot;OrbletMarketBonus&quot;, 5, 0) / 100) <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 56, 0) / 1000</b>
</pre>

</details>

### `RI_mobs`

- **Added** JellyOperation("RoG_BonusQTY", 35, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 35, 0)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    Talent(2, 229 = REGAL INTERVENTION)
    + 10 * RoyalG(
        &quot;isMapPurified&quot;,
        save.CurrentMap, 0
    )
    + SushiStuff(&quot;RoG_BonusQTY&quot;, 61, 0)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 35, 0)</b>
)
</pre>

</details>

### `XtraClearKillz`

- **Added** JellyOperation("RoG_BonusQTY", 2, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 2, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return max(1, getbonus2(1, 231, -1))
    * (
        1
        + (
            Thingies(&quot;OrbletMarketBonus&quot;, 3, 0)
            + Spelunk(&quot;BigFishBonuses&quot;, 6, 0)
        ) / 100
    )
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 2, 0) / 100)</b>
</pre>

</details>
