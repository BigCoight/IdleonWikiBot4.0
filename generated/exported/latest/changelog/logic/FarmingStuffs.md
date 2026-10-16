# FarmingStuffs

1.22 → 1.23. *2 added, 5 changed.*

**New rules (2):** `ExoticOrganicsLEFT`, `LandRankEXPmulti`

### `BeanTradeQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.FarmiBeanDN = 0
e = save.FarmCrop
<s>o = len(</s>t = keys(e)
<b>o = len(t</b>)
u = 0
while u &lt; o:
    h = t[u++]
    e = cache.DNSM
    e.FarmiBeanDN2 = h
    for index in range(len(CustomLists.SeedInfo)):
        if cache.DNSM.FarmiBeanDN2 &lt;= CustomLists.SeedInfo[index][3]:
            e = cache.DNSM
            e.FarmiBeanDN = cache.DNSM.FarmiBeanDN + save.FarmCrop[str(h)] * pow(2.5, index)
                * pow(
                    1.08,
                    cache.DNSM.FarmiBeanDN2
                    - CustomLists.SeedInfo[index][2]
                )
            break
return pow(cache.DNSM.FarmiBeanDN, 0.5)
    * (1 + FarmingStuffs(&quot;BasketUpgQTY&quot;, 0, 6) / 100)
    * (
        1
        + (
            25 * Ninja(&quot;EmporiumBonus&quot;, 15, 0)
            + 5 * AchieveStatus(363 = Crop Flooding)
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 16, 0)
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 17, 0)
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 18, 0)
            + Summoning(&quot;VaultUpgBonus&quot;, 85, 0)
        ) / 100
    )
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 19, 0) / 100)
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 20, 0) / 100)
</pre>

</details>

### `ExoticBonusQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if cache.DNSM.ExoticFarmBon is not set
    or t == -1:
    cache.DNSM.ExoticFarmBon = []
    cache.DNSM.ExoticFarmDN = 0
    for index in range(80): # walks save.FarmUpg[20..99 = Exotic Market levels]
        cache.DNSM.ExoticFarmDN += ceil(save.FarmUpg[round(20 + index)])
        if CustomLists.MarketExoticInfo[index][4] == 1:
            cache.DNSM.ExoticFarmBon.push(
                CustomLists.MarketExoticInfo[index][3]
                * (
                    save.FarmUpg[round(20 + index)]
                    / (1000 + save.FarmUpg[round(20 + index)])
                )
            )
        else:
            cache.DNSM.ExoticFarmBon.push(
                CustomLists.MarketExoticInfo[index][3]
                * save.FarmUpg[round(20 + index)]
            )
        <b>if index in save.Spelunk[50]:</b>
            <b>cache.DNSM.ExoticFarmBon[index] = 2 * cache.DNSM.ExoticFarmBon[index]</b>
        <b>if index == 39:</b>
            <b>cache.DNSM.ExoticFarmBon[index] = min(50, cache.DNSM.ExoticFarmBon[index])</b>
    cache.DNSM.ExoticFarmBon.push(cache.DNSM.ExoticFarmDN)
    if cache.DNSM.ExoticFarmDN is set:
        deletee.ExoticFarmDN
return if t == -1 then 0 else if t == 99
    then cache.DNSM.ExoticFarmBon[80]
    else cache.DNSM.ExoticFarmBon[floor(t)]
</pre>

</details>

### `ExoticLVQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>if i in save.Spelunk[50]</b>
    <b>then</b> ceil(
        <b>1.5 * (Log2(t) / 2 + getLOG(t))</b>
        <b>* (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 38, 0) / 100)</b>
        <b>* (1 + Thingies(&quot;LegendPTS_bonus&quot;, 8, 0) / 100)</b>
    <b>)</b>
    <b>else ceil(</b>
        (Log2(t) / 2 + getLOG(t))
        * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 38, 0) / 100)
        * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 8, 0) / 100)
    )
</pre>

</details>

### `PlotRankGain`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>(1 + MenagerieStuff(&quot;BoostQTY&quot;, 19, 0) / 100)</b>
    <b>*</b> (1 + getbonus2(1, 206, -1) / 100)
    * (
        1
        + (
            FarmingStuffs(&quot;BasketUpgQTY&quot;, 0, 7)
            + (
                FarmingStuffs(&quot;ExoticBonusQTY&quot;, 9, 0)
                + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 10, 0)
            )
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 11, 0)
        ) / 100
    )
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 12, 0) / 100)
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 13, 0) / 100)
</pre>

</details>

### `StickerBonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>if t != 1 and t != 2</b>
    <b>or not</b> (
        <b>i == 99</b>
        <b>and MenagerieStuff(&quot;UnlockOwned&quot;, 22, 0) == 1 or i == 100</b>
        <b>and MenagerieStuff(&quot;UnlockOwned&quot;, 22, 0) == 0</b>
    <b>)</b>
    <b>then (</b>
        1
        + (
            ResearchStuff(&quot;Grid_Bonus&quot;, 68, 2) + 30
            * Summoning(&quot;EventShopOwned&quot;, 37, 0)
        ) / 100
    )
    * (1 + 20 * GamingStatType(&quot;SuperBitType&quot;, 62, 0) / 100)
    * save.Research[9][floor(t)]
    * CustomLists.Research[25 = StickerBonus][floor(t)] <b>else 0</b>
</pre>

</details>
