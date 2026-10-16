# Summoning2

1.22 → 1.23. *6 changed.*

### `ExpRateCook`

- **Added** MenagerieStuff("BoostQTY", 21, 0), as a percentage bonus
  <br>`* (1 + MenagerieStuff("BoostQTY", 21, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return 2
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 0, 99) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 1, 99) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 2, 99) / 100)
    <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 21, 0) / 100)</b>
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 4, 99) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 190, 0) / 100)
    * (1 + 40 * GamingStatType(&quot;SuperBitType&quot;, 68, 0) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 5, 99) / 100)
    * (1 + 2 * Companions(87 = Rift Spooker))
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 2, 17) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials[&quot;7cookmastery&quot;]
            + ArcadeBonus(69 = +{% Cook Mastery EXP)
            + SaltLick(10 = +{% Cooking Mastery EXP gain a feature un…)
        ) / 100
    )
</pre>

</details>

### `OwlBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if t != -1<i>:</i>
    e = <i>cache.DNSM.OwlBonus is</i> not <i>set</i>
else<b>:</b>
    e = true
<b>if e:</b>
    <b>Thingies_value = 1 + Thingies(&quot;LegendPTS_bonus&quot;</b>, <i>26, 0) / 100</i>
    <i>cache.DNSM.OwlBonus</i> = []
    <s>,</s>
        <s>r = cache.DNSM.OwlBonus = temp,</s>cache.DNSM.OwlBonus.push(0)
    <s>,</s>cache.DNSM.OwlBonus.push(0)
    <s>,</s>cache.DNSM.OwlBonus.push(0)
    <s>,</s>cache.DNSM.OwlBonus.push(0)
    <s>,</s>cache.DNSM.OwlBonus.push(0)
    <s>,</s>cache.DNSM.OwlBonus.push(0)
    <i>cache.DNSM.OwlBonusAll</i> = 100
        * Summoning(&quot;OwlMegafeather&quot;, 1, 0) + (100 * Summoning(&quot;OwlMegafeather&quot;, 3, 0) + (100 * Summoning(&quot;OwlMegafeather&quot;, 5, 0) + (100 * Summoning(&quot;OwlMegafeather&quot;, 7, 0) + (100 * min(1, Summoning(&quot;OwlMegafeather&quot;, 9, 0)) + 50 * max(0, Summoning(&quot;OwlMegafeather&quot;, 9, 0) - 1)))))
    <s>, r.OwlBonusAll = temp,</s>cache.DNSM.OwlBonus[0] = 5 * <i>Thingies_value</i>
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil(save.OptionsListAccount[255] / 6))
    <s>,</s>cache.DNSM.OwlBonus[1] = 10 * <i>Thingies_value</i>
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 1) / 6))
    <s>,</s>cache.DNSM.OwlBonus[2] = 2 * <i>Thingies_value</i>
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 2) / 6))
    <s>,</s>cache.DNSM.OwlBonus[3] = 4 * <i>Thingies_value</i>
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 3) / 6))
    <s>,</s>cache.DNSM.OwlBonus[4] = <i>Thingies_value</i>
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 4) / 6))
    <s>,</s>cache.DNSM.OwlBonus[5] = 2 * <i>Thingies_value</i>
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 5) / 6))
<i>return</i> if t == -1 then 0 else cache.DNSM.OwlBonus[floor(t)]<s>)</s>
</pre>

</details>

### `OwlFeatherRate`

- **Added** Breeding("PetArenaCrucBonus", "0", 1, 0), as a multiplier, 4 per unit
  <br>`* (1 + 4 * Breeding("PetArenaCrucBonus", "0", 1, 0))`

<details><summary>the whole rule</summary>

<pre>
return (1 + 9 * Summoning(&quot;OwlMegafeather&quot;, 0, 0))
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 0, 18) / 100)
    <b>* (1 + 4 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 1, 0))</b>
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 21, 0) / 100)
    * (1 + Summoning2(&quot;MeritocBonusz&quot;, 12, 0) / 100)
    * (1 + Holes(&quot;GambitBonuses&quot;, 8, 0) / 100)
    * (
        save.OptionsListAccount[254]
        + 5 * save.OptionsListAccount[259]
        + 2 * Summoning(&quot;OwlMegafeather&quot;, 4, 0) * save.OptionsListAccount[257]
        + 4 * Summoning(&quot;OwlMegafeather&quot;, 4, 0) * save.OptionsListAccount[261]
    )
    * (1 + 5 * save.OptionsListAccount[256] / 100)
    * pow(
        3 + 2
        * Summoning(&quot;OwlMegafeather&quot;, 6, 0),
        save.OptionsListAccount[258]
    )
    * (
        1
        + save.OptionsListAccount[264 = Orion shiny feathers owned]
        * save.OptionsListAccount[260] / 100
    )
</pre>

</details>

### `OwlFeatherShinyGen`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>if</i> save.OptionsListAccount[260] &gt; 0
    and randomFloat() * (pow(1.1, save.OptionsListAccount[264 = Orion shiny feathers owned]) / max(1, Summoning(&quot;OwlFeatherRate&quot;, 0, 0) * t)) &lt; 0.000001<i>:</i>
    save.OptionsListAccount[264 = Orion shiny feathers owned] +<b>=</b> 1
<i>return</i> 0<s>)</s>
</pre>

</details>

### `SummRockEssGen`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>StampBonus_value = 1 +</i> (
    <i>StampBonus(&quot;123Ess&quot;)</i>
    <i>+ Summoning(&quot;VaultUpgBonus&quot;, 87, 0)</i>
<i>) / 100</i>
<i>StampBonus_value2 = 1 + (</i>
    <i>StampBonus(&quot;456Ess&quot;)</i>
    <i>+ Summoning(&quot;VaultUpgBonus&quot;, 87, 0)</i>
<i>) / 100</i>
<i>cache.DNSM.SumAllEss</i> = (1 + Summoning(&quot;WinBonus&quot;, 5, 0) / 100)
    * (1 + Holes(&quot;LampBonuses&quot;, 2, 2) / 100)
    * (1 + Holes(&quot;GambitBonuses&quot;, 5, 0) / 100)
    <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 14, 0) / 100)</b>
    * pow(1.4, save.GemItemsPurchased[137])
    * (1 + Ninja(&quot;PristineBon&quot;, 12, 0) / 100)
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 1, 17) / 100)
… 22 unchanged lines
        ) / 100
    )
    * (1 + Summoning(&quot;VotingBonusz&quot;, 28, 0) / 100)
<s>,</s>
    <s>cache.DNSM.SumAllEss = temp,</s>if Summoning(&quot;SummRockUnlocked&quot;, t, 0) == 0<i>:</i>
    <i>return</i> 0
<i>elif</i> t == 0<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 15 unchanged lines
            ) / 100
        )
        * (1 + StampBonus(&quot;WhiteEss&quot;) / 100)
<i>elif</i> t == 1<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 6 unchanged lines
            + Summoning(&quot;SummVictories&quot;, 1, 0)
            * Summoning(&quot;SummUpgBonus&quot;, 11, 0) / 100
        )
        * (1 + Summoning(&quot;SummUpgBonus&quot;, 4, 0) / 100) * <i>StampBonus_value</i>
<i>elif</i> t == 2<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 6 unchanged lines
            + Summoning(&quot;SummVictories&quot;, 2, 0)
            * Summoning(&quot;SummUpgBonus&quot;, 18, 0) / 100
        )
        * (1 + Summoning(&quot;SummUpgBonus&quot;, 13, 0) / 100) * <i>StampBonus_value</i>
<i>elif</i> t == 3<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 5 unchanged lines
            + Summoning(&quot;SummVictories&quot;, 3, 0)
            * Summoning(&quot;SummUpgBonus&quot;, 27, 0) / 100
        )
        * (1 + Summoning(&quot;SummUpgBonus&quot;, 23, 0) / 100) * <i>StampBonus_value</i>
<i>elif</i> t == 4<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 6 unchanged lines
            + Summoning(&quot;SummVictories&quot;, 4, 0)
            * Summoning(&quot;SummUpgBonus&quot;, 38, 0) / 100
        )
        * (1 + Summoning(&quot;SummUpgBonus&quot;, 33, 0) / 100) * <i>StampBonus_value2</i>
<i>elif</i> t == 5<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 6 unchanged lines
            + Summoning(&quot;SummVictories&quot;, 5, 0)
            * Summoning(&quot;SummUpgBonus&quot;, 46, 0) / 100
        )
        * (1 + Summoning(&quot;SummUpgBonus&quot;, 44, 0) / 100) * <i>StampBonus_value2</i>
<i>elif</i> t == 6<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 5 unchanged lines
            + Summoning(&quot;SummVictories&quot;, 6, 0)
            * Summoning(&quot;SummUpgBonus&quot;, 54, 0) / 100
        )
        * (1 + Summoning(&quot;SummUpgBonus&quot;, 53, 0) / 100) * <i>StampBonus_value2</i>
<i>elif</i> t == 7
    and Spelunk(&quot;DoWeHaveLoreN1&quot;, 4, 0) == 1<i>:</i>
    <i>return</i> 10
        * cache.DNSM.SumAllEss
        * (
            1
… 6 unchanged lines
            * Summoning(&quot;SummUpgBonus&quot;, 73, 0) / 100
        )
        * (1 + Summoning(&quot;VaultUpgBonus&quot;, 87, 0) / 100)
else<b>:</b>
    <b>return</b> 0<s>)</s>
</pre>

</details>

### `VotingBonusz`

- **Added** `= VotingBonusz, in 3 places`

<details><summary>the whole rule</summary>

<pre>
return if &quot;GemShop&quot; == getCurrentSceneName() then 0 else if t == 1
    then if save.PixelHelperActor[25].ActorEvents_670._GenINFO[36] == 1
    or save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] &lt; CustomLists.NinjaInfo[38 <b>= VotingBonusz</b>][round(2 + 3 * max(1, save.PixelHelperActor[25].ActorEvents_670._GenINFO[36]))]
    then CustomLists.NinjaInfo[38 <b>= VotingBonusz</b>][round(1 + 3 * t)]
    * Summoning(&quot;VotingBonuszMulti&quot;, 0, 0) else 0
    else if t == save.PixelHelperActor[25].ActorEvents_670._GenINFO[36]
    then CustomLists.NinjaInfo[38 <b>= VotingBonusz</b>][round(1 + 3 * t)]
    * Summoning(&quot;VotingBonuszMulti&quot;, 0, 0) else 0
</pre>

</details>
