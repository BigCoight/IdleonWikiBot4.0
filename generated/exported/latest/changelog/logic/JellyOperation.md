# JellyOperation

1.22 → 1.23. *8 changed.*

### `CanWeBuyUpg`

- **Retuned** `Research_entry  ->  JellyUpgradeOrder_entry, in 4 places`
- **Added** `= JellyUpgradeOrder, in 2 places`

<details><summary>the whole rule</summary>

<pre>
<i>JellyUpgradeOrder_entry</i> = floor(CustomLists.Research[44 <b>= JellyUpgradeOrder</b>][floor(t)])
return if (
    save.Research[17][floor(CustomLists.Research[44 <b>= JellyUpgradeOrder</b>][floor(max(0, round(t - 1)))])] &gt;= 1 or t == 0
)
    and save.Research[7][11] &gt;= JellyOperation(&quot;UpgCost&quot;, t, 0)
    and (
        save.Research[17][<i>JellyUpgradeOrder_entry</i>] &lt; CustomLists.JellyUPG[<i>JellyUpgradeOrder_entry</i>][1]
        or CustomLists.JellyUPG[<i>JellyUpgradeOrder_entry</i>][1] &gt; 998
    ) then 1 else 0
</pre>

</details>

### `CellDMG`

- **Added** Thingies("LegendPTS_bonus", 41, 0), as a percentage bonus
  <br>`* (1 + Thingies("LegendPTS_bonus", 41, 0) / 100)`
- **Added** save.Sailing[3][40], as a percentage bonus
  <br>`* (1 + 10 * save.Sailing[3][40] / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        JellyOperation(&quot;UpgradeQTY&quot;, 18, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 19, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 20, 0)
        + GamingStatType(&quot;PaletteBonus&quot;, 1, 0)
    ) / 100
)
    <b>* (1 + Thingies(&quot;LegendPTS_bonus&quot;, 41, 0) / 100)</b>
    <b>* (1 + 10 * save.Sailing[3][40] / 100)</b>
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 21, 0) / 100)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 22, 0) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 185, 0) / 100)
    * (
        1
        + JellyOperation(&quot;UpgradeQTY&quot;, 32, 0)
        * floor(JellyOperation(&quot;CellLV_tot&quot;, 0, 0) / 100) / 100
    )
    * (
        1
        + (
            JellyOperation(&quot;FeverBonus&quot;, 0, 0)
            + JellyOperation(&quot;FeverBonus&quot;, 1, 0)
            + JellyOperation(&quot;FeverBonus&quot;, 4, 0)
        ) / 100
    )
</pre>

</details>

### `CurrencyMulti`

- **Added** `+ 11`
- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        JellyOperation(&quot;UpgradeQTY&quot;, 23, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 24, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 25, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 33, 0) * JellyOperation(&quot;CellLV_tot&quot;, 0, 0) <b>+ 11</b>
    ) / 100
)
    * (1 + ArcadeBonus(72 = <i>}x</i> Jelly Bloodcells) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 187, 0) / 100)
    * (1 + JellyOperation(&quot;FeverBonus&quot;, 2, 0) / 100)
    * (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 24, 0) / 100)
    * JellyOperation(&quot;DPSmulti&quot;, 23, 0)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 26, 0) / 100)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 27, 0) / 100)
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 15, 0) / 100)
</pre>

</details>

### `RoG_BonusQTY`

- **Added** `= RoG_BonusQTY`

<details><summary>the whole rule</summary>

<pre>
return if save.Research[7][9] &gt; t or i == 99
    then CustomLists.Research[47 <b>= RoG_BonusQTY</b>][floor(t)] else 0
</pre>

</details>

### `SlotPurchasesLeft`

- **Added** `+ min(3, ceil(save.Spelunk[18][41] / 2))`

<details><summary>the whole rule</summary>

<pre>
return round(
    JellyOperation(&quot;UpgradeQTY&quot;, 9, 0)
    + (
        JellyOperation(&quot;UpgradeQTY&quot;, 8, 0)
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 44, 0)
        + Thingies(&quot;Have_ban_j&quot;, 0, 0)
        <b>+ min(3, ceil(save.Spelunk[18][41] / 2))</b>
    )
    - len(save.Research[18])
)
</pre>

</details>

### `SlotUnlocked`

- **Added** `= SlotUnlocked, in 4 places`

<details><summary>the whole rule</summary>

<pre>
i = cache.DNSM
if cache.DNSM.JellySlotz is not set:
    s = []
    cache.DNSM.JellySlotz = s
    for s in range(len(CustomLists.Research[50 <b>= SlotUnlocked</b>])):
        cache.DNSM.JellyDN1 = s
        if s in save.Research[18]:
            for index in range(floor(str(CustomLists.Research[50 <b>= SlotUnlocked</b>][floor(cache.DNSM.JellyDN1)]).split(&quot;,&quot;)[2])):
                cache.DNSM.JellyDN2 = index
                for index2 in range(floor(str(CustomLists.Research[50 <b>= SlotUnlocked</b>][floor(cache.DNSM.JellyDN1)]).split(&quot;,&quot;)[1])):
                    cache.DNSM.JellySlotz.push(round(str(CustomLists.Research[50 <b>= SlotUnlocked</b>][floor(cache.DNSM.JellyDN1)]).split(&quot;,&quot;)[0] + index2 + 18 * cache.DNSM.JellyDN2))
    cache.DNSM.JellySlotz.push(77)
    cache.DNSM.JellySlotz.push(95)
    cache.DNSM.JellySlotz.push(78)
    cache.DNSM.JellySlotz.push(96)
    if save.Research[7][9] &gt; 0:
        cache.DNSM.JellySlotz.push(76)
        cache.DNSM.JellySlotz.push(94)
    if save.Research[7][9] &gt; 1:
        cache.DNSM.JellySlotz.push(75)
        cache.DNSM.JellySlotz.push(93)
return if t in cache.DNSM.JellySlotz then 1 else 0
</pre>

</details>

### `UpgCost`

- **Retuned** `Research_entry  ->  JellyUpgradeOrder_entry, in 5 places`
- **Added** `= JellyUpgradeOrder`

<details><summary>the whole rule</summary>

<pre>
<i>JellyUpgradeOrder_entry</i> = floor(CustomLists.Research[44 <b>= JellyUpgradeOrder</b>][floor(t)])
cache.DNSM.JellzUpgCostDN = 1
if CustomLists.JellyUPG[<i>JellyUpgradeOrder_entry</i>][4] != 0:
    cache.DNSM.JellzUpgCostDN = CustomLists.JellyUPG[<i>JellyUpgradeOrder_entry</i>][4]
return if t == 0 then 0 else max(0.1, cache.DNSM.JellzUpgCostDN) * (1 + t / 7) * (6 + 5 * t + pow(max(0, t), 2)) * pow(1.4 + max(0, t - 3) / 30, max(0, t - 4)) * pow(1.3, max(0, t - 20))
    * (1 / (1 + JellyOperation(&quot;UpgradeQTY&quot;, 34, 0) / 100))
    * pow(
        CustomLists.JellyUPG[<i>JellyUpgradeOrder_entry</i>][2],
        save.Research[17][<i>JellyUpgradeOrder_entry</i>]
    )
</pre>

</details>

### `UpgradeQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>if round(t) in save.Spelunk[53] then 2</b>
    <b>*</b> CustomLists.JellyUPG[floor(t)][3]
    * save.Research[17][floor(t)]
    <b>else CustomLists.JellyUPG[floor(t)][3]</b>
    <b>* save.Research[17][floor(t)]</b>
</pre>

</details>
