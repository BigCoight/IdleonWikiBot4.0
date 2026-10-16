# Spelunk

1.22 → 1.23. *6 changed.*

### `AmberGain`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
… 8 unchanged lines
return (1 + cache.DNSM.SpelunkyDNamb / 100)
    * (1 + cache.DNSM.SpelunkyDNamb2 / 100)
    * (1 + 14 * Spelunk(&quot;ShopUpgBonus&quot;, 67, 0))
    * (1 + ArcadeBonus(55 = <i>}x</i> Spelunking Amber) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 28, 0) / 100)
    * (
        1
… 52 unchanged lines
</pre>

</details>

### `GrandDiscoveries_FindChance`

- **Added** Spelunk("ChapterBonus", 6, 1), as a multiplier, floored at 1, in 2 places
  <br>`* max(1, Spelunk("ChapterBonus", 6, 1))`

<details><summary>the whole rule</summary>

<pre>
return if i == 999 then 0.00004
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 43, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 6, 0) / 100)
    * (1 + Spelunk(&quot;ChapterBonus&quot;, 4, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 31, 0) / 100)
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
    <b>* max(1, Spelunk(&quot;ChapterBonus&quot;, 6, 1))</b> else 0.00004
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 43, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 6, 0) / 100)
    * (1 + Spelunk(&quot;ChapterBonus&quot;, 4, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 31, 0) / 100)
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
    <b>* max(1, Spelunk(&quot;ChapterBonus&quot;, 6, 1))</b>
</pre>

</details>

### `HolesToNextFloor`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return floor(min(3<b>, max(1</b>, 1 + (randomFloat() + (Spelunk(&quot;ShopUpgBonus&quot;, 18, 0) + cache.DNSM.AlchBubbles.M11) / 100)))<b>)</b>
</pre>

</details>

### `POW_multi`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return (1 + Summoning(&quot;WinBonus&quot;, 27, 0) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 20, 0) / 100)
    <b>* (1 + Thingies(&quot;ClamWorkBonus&quot;, 11, 0))</b>
    <b>* (</b>
        <b>30 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 3, 0)</b>
        <b>+ 50 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 8, 0) + 1</b>
    <b>)</b>
    <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 22, 0) / 100)</b>
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 38, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 21, 0) / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 6, 0) / 100)
    * (1 + 15 * save.Tasks[2][6][0] / 100)
    * max(1, pow(2, save.GemItemsPurchased[43]))
    * (
        max(1, Spelunk(&quot;ChapterBonus&quot;, 1, 2))
        * max(1, Spelunk(&quot;ChapterBonus&quot;, 5, 0))
        * max(1, Spelunk(&quot;ChapterBonus&quot;, 4, 2))
        <b>* max(1, Spelunk(&quot;ChapterBonus&quot;, 6, 2))</b>
        * max(1, Companions(143 = Boomy Mine))
        * max(1, 100 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][10])
        / (1 + min(99, 99 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][9]))
… 35 unchanged lines
</pre>

</details>

### `SpelunkingExpMulti`

- **Added** Spelunk("ChapterBonus", 6, 0), additive
  <br>`+ Spelunk("ChapterBonus", 6, 0)`

<details><summary>the whole rule</summary>

<pre>
return max(
    1,
    Holes(&quot;GambitBonuses&quot;, 14, 0) / 100
    + (
        1
        + (
            25 * RiftStuff(&quot;RiftSkillBonus,18&quot;, 0)
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 47, 0)
            + CardBonus(97 = +{% Spelunking EXP)
            + Spelunk(&quot;ChapterBonus&quot;, 1, 1)
            <b>+ Spelunk(&quot;ChapterBonus&quot;, 6, 0)</b>
            + Spelunk(&quot;ChapterBonus&quot;, 3, 1)
        ) / 100
    )
    * (
        1
        + (
            RandomEvent(&quot;KillroyBonuses&quot;, 5, 0)
            + ArcadeBonus(56 = +{% Spelunk XP multi)
            + Spelunk(&quot;ShopUpgBonus&quot;, 59, 0)
        ) / 100
    )
    * SkillStats(&quot;AllSkillxpMULTI&quot;)
    * (
        1
        + (
            Spelunk(&quot;ShopUpgBonus&quot;, 45, 0)
            + GoldFoodBonuses(&quot;SpelunkEXPz&quot;)
            + cache.DNSM.MealBonusesS.SplkExp
            + StampBonus(&quot;spelunkxp&quot;)
            + ArbitraryCode(&quot;StatueBonusGiven30&quot;)
        ) / 100
    )
    * (1 + SkillStats(&quot;AllSkillxpz&quot;) / 10 / 100)
    * max(1, getbonus2(2, 236, -1))
    * (1 + min(1, GetSetBonus(&quot;PREHISTORIC_SET&quot;, &quot;Bonus&quot;, 0, 0) / 100))
)
</pre>

</details>

### `isBigFishUpgUnlocked`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.SpelunkyDN = 0
e = save.PlayerDATABASE
<s>o = len(</s>s = keys(e)
<b>o = len(s</b>)
i = 0
while i &lt; o:
    temp = s[i++]
    e = cache.DNSM
    e.SpelunkyDN = cache.DNSM.SpelunkyDN + save.PlayerDATABASE[str(temp)].Lv0[0]
return if cache.DNSM.SpelunkyDN &gt; Spelunk(
    &quot;BigFishUpgLVREQ&quot;, t, 0
) or t == 0 then 1 else 0
</pre>

</details>
