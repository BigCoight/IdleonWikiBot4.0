# Spelunk

1.21 → 1.22. *4 changed.*

### `GrandDiscoveries_FindChance`

- **Added** JellyOperation("RoG_BonusQTY", 31, 0), as a percentage bonus, in 2 places
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 31, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return if i == 999 then 0.00004
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 43, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 6, 0) / 100)
    * (1 + Spelunk(&quot;ChapterBonus&quot;, 4, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 31, 0) / 100)</b>
    * (
        1
        + save.Lv0[19]
        * (
            Minehead(&quot;BonusQTY&quot;, 14, 0)
            + SushiStuff(&quot;RoG_BonusQTY&quot;, 21, 0)
        ) / 100
    )
    * (1 + Holes2(&quot;Cglunko_upgBon&quot;, 20, 0) / 100)
    * max(1, getbonus2(1, 238, -1))
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 55, 0) / 100) else 0.00004
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 43, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 6, 0) / 100)
    * (1 + Spelunk(&quot;ChapterBonus&quot;, 4, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 31, 0) / 100)</b>
    * (1 / pow(2, save.Spelunk[44][floor(t)]))
    * (1 + min(4, 4 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][9]))
    * (
        1
        + save.Lv0[19]
        * (
            Minehead(&quot;BonusQTY&quot;, 14, 0)
            + SushiStuff(&quot;RoG_BonusQTY&quot;, 21, 0)
        ) / 100
    )
    * (1 + Holes2(&quot;Cglunko_upgBon&quot;, 20, 0) / 100)
    * max(1, getbonus2(1, 238, -1))
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 55, 0) / 100)
</pre>

</details>

### `POW_multi`

- **Added** JellyOperation("RoG_BonusQTY", 38, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 38, 0) / 100)`
- **Added** JellyOperation("RoG_BonusQTY", 21, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 21, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + Summoning(&quot;WinBonus&quot;, 27, 0) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 20, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 38, 0) / 100)</b>
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 21, 0) / 100)</b>
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 6, 0) / 100)
    * (1 + 15 * save.Tasks[2][6][0] / 100)
    * max(1, pow(2, save.GemItemsPurchased[43]))
… 42 unchanged lines
</pre>

</details>

### `ShopUpgCost`

- **Added** JellyOperation("RoG_BonusQTY", 22, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 22, 0)`

<details><summary>the whole rule</summary>

<pre>
Spelunk_entry = save.Spelunk[5][floor(t)]
temp = 1
    / (
        1
        + max(
            0,
            getbonus2(1, 235, -1)
            * cache.DNSM.CalcTalentMAP[235]
        ) / 100
    )
cache.DNSM.SpelunkyDN = temp
    * (1 / (1 + cache.DNSM.MealBonusesS.SplkUpg * max(1, min(2, 1 + floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[0])].Lv0[19] / 50))) / 100)) * (10 + Spelunk_entry)
    * max(
        0.1, 1
        - <b>(</b>
            max(
                SushiStuff(&quot;RoG_BonusQTY&quot;, 6, 0),
                SushiStuff(&quot;RoG_BonusQTY&quot;, 27, 0)
            <b>)</b>
            <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 22, 0)</b>
        ) / 100
    )
    * CustomLists.SpelunkUpg[floor(t)][1]
    * pow(9.5, CustomLists.SpelunkUpg[floor(t)][7])
    * pow(6.3, CustomLists.SpelunkUpg[floor(t)][8])
if t &gt;= 52:
    cache.DNSM.SpelunkyDN = 10000000 * cache.DNSM.SpelunkyDN
if t &gt;= 66:
    cache.DNSM.SpelunkyDN = 1000000000 * cache.DNSM.SpelunkyDN
return if Spelunk_entry == -1 then cache.DNSM.SpelunkyDN else 0.25
    * cache.DNSM.SpelunkyDN
    * pow(CustomLists.SpelunkUpg[floor(t)][2], Spelunk_entry) + (pow(Spelunk_entry, 2) + 5 * Spelunk_entry)
</pre>

</details>

### `SpelunkingMultiOre`

- **Retuned** a constant, 99 becomes 100
  <br>`99  ->  100`
- **Added** JellyOperation("RoG_BonusQTY", 47, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 47, 0)`

<details><summary>the whole rule</summary>

<pre>
return min(
    <i>100</i>, 2
    + cache.DNSM.AlchBubbles.W11
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 47, 0</b>)
<b>)</b>
</pre>

</details>
