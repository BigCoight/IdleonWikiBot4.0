# Summoning

1.22 → 1.23. *6 changed.*

### `OwlCost`

- **Added** MenagerieStuff("OrionCheapener", t, 0), multiplicative, in 2 places
  <br>`* MenagerieStuff("OrionCheapener", t, 0)`

<details><summary>the whole rule</summary>

<pre>
return if t == 0 then 1
    / (1 + 10 * save.OptionsListAccount[257] / 100)
    * (1 / (1 + 20 * save.OptionsListAccount[261] / 100))
    * (
        1
        / (
            1
            + Summoning(&quot;OwlMegafeather&quot;, 2, 0)
            * save.OptionsListAccount[254] / 100
        )
    )
    <b>* MenagerieStuff(&quot;OrionCheapener&quot;, t, 0)</b>
    * CustomLists.Owlz[floor(t)][1]
    * save.OptionsListAccount[floor(254 + t)]
    * pow(
        max(
            1.05,
            CustomLists.Owlz[floor(t)][2] - 0.025
            * Summoning(&quot;OwlMegafeather&quot;, 8, 0)
        ),
        save.OptionsListAccount[floor(254 + t)]
    ) else 1
    / (1 + 10 * save.OptionsListAccount[257] / 100)
    * (1 / (1 + 20 * save.OptionsListAccount[261] / 100))
    * (
        1
        / (
            1
            + Summoning(&quot;OwlMegafeather&quot;, 2, 0)
            * save.OptionsListAccount[254] / 100
        )
    )
    <b>* MenagerieStuff(&quot;OrionCheapener&quot;, t, 0)</b>
    * CustomLists.Owlz[floor(t)][1]
    * pow(
        CustomLists.Owlz[floor(t)][2],
        save.OptionsListAccount[floor(254 + t)]
    )
</pre>

</details>

### `RooCatchFishQTY`

- **Added** Breeding("PetArenaCrucBonus", "0", 7, 0), as a multiplier, 3 per unit
  <br>`* (1 + 3 * Breeding("PetArenaCrucBonus", "0", 7, 0))`

<details><summary>the whole rule</summary>

<pre>
return (1 + min(5, save.OptionsListAccount[275]))
    * max(
        1, 1 + 0.5
        * (save.OptionsListAccount[275] - 5)
        * Summoning(&quot;RooMegafeather&quot;, 5, 0)
    )
    * Summoning(&quot;RooRESETbon&quot;, 0, 0)
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 45, 0) / 100)
    <b>* (1 + 3 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 7, 0))</b>
    * (1 + Holes(&quot;GambitBonuses&quot;, 8, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 20, 0) / 100)
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 1, 18) / 100)
    * (1 + Summoning2(&quot;MeritocBonusz&quot;, 12, 0) / 100)
    * (1 + 4 * Summoning(&quot;EventShopOwned&quot;, 52, 0))
    * (
        10 * save.OptionsListAccount[268]
        + (
            100
            * save.OptionsListAccount[297] + 1000
            * save.OptionsListAccount[304]
        )
        + 50 * save.OptionsListAccount[273]
        + 200 * save.OptionsListAccount[278]
    )
    * Summoning(&quot;RooShinyMulti&quot;, -1, 0)
    * (1 + 8 * save.OptionsListAccount[299] / 100)
</pre>

</details>

### `RooCost`

- **Added** MenagerieStuff("PoppyCheapener", t, 0), multiplicative
  <br>`* MenagerieStuff("PoppyCheapener", t, 0)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.RooDN1 = 1
if t == 0:
    cache.DNSM.RooDN1 = 1 + save.OptionsListAccount[268]
cache.DNSM.RooDN1 *= (1 / (1 + 10 * save.OptionsListAccount[272] / 100))
    * (1 / (1 + 3 * Summoning(&quot;EventShopOwned&quot;, 52, 0)))
    * (1 / (1 + 15 * save.OptionsListAccount[300] / 100))
    * (
        1
        / (
            1 + 5
            * Summoning(&quot;RooMegafeather&quot;, 10, 0)
            * save.OptionsListAccount[304] / 100
        )
    )
return cache.DNSM.RooDN1
    * (1 / max(1, Summoning(&quot;RooRESETbon&quot;, 2, 0)))
    <b>* MenagerieStuff(&quot;PoppyCheapener&quot;, t, 0)</b>
    * CustomLists.Owlz[floor(t + 9)][1]
    * pow(
        CustomLists.Owlz[floor(t + 9)][2],
        save.OptionsListAccount[floor(268 + t)]
    )
</pre>

</details>

### `SummEXPgain`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return max(1, getbonus2(1, 596, -1))
    * SkillStats(&quot;AllSkillxpMULTI&quot;)
    * (
        1
        + (
            cache.DNSM.AlchVials[&quot;6SummEXP&quot;]
            + 3 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w6b1&quot;)
            + MealBonus(&quot;zSummonExp&quot;)
            + MainframeBonus(16)
            + Summoning(&quot;VaultUpgBonus&quot;, 84, 0)
        ) / 100
    )
    * (1 + ArcadeBonus(53 = <i>}x</i> Summon XP multi) / 100)
    * (1 + Companions(121 = Lampar))
    * (
        1
        + (
            Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 25, -1)
            + 25 * RiftStuff(&quot;RiftSkillBonus,17&quot;, 0)
            + StampBonus(&quot;SummonExp&quot;)
            + cache.DNSM.StarSigns[77]
            + GuildBonuses(14 = Skilley Skillet)
            + Summoning(&quot;VotingBonusz&quot;, 28, 0)
        ) / 100
    )
</pre>

</details>

### `UpgCost`

- **Added** MenagerieStuff("SumCostReduxMena", t, 0), multiplicative
  <br>`* MenagerieStuff("SumCostReduxMena", t, 0)`

<details><summary>the whole rule</summary>

<pre>
return 1
    / (
        1
        + getbonus2(1, 595, -1)
        * max(0, floor(cache.DNSM.CalcTalentMAP[595] / 100)) / 100
    )
    * (1 / (1 + Summoning(&quot;SummUpgBonus&quot;, 49, 0) / 100))
    * (1 / (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 27, 0) / 100))
    * max(
        0.1, 1
        - max(
            SushiStuff(&quot;RoG_BonusQTY&quot;, 9, 0),
            SushiStuff(&quot;RoG_BonusQTY&quot;, 34, 0)
        ) / 100
    )
    * (
        1
        / (
            1
            + ArcaneType(&quot;ArcaneUpgBonus&quot;, 54, 0)
            * save.OptionsListAccount[319] / 100
        )
    )
    * (1 / (1 + Summoning(&quot;SummUpgBonus&quot;, 57, 0) / 100))
    * (1 / (1 + Summoning(&quot;SummUpgBonus&quot;, 72, 0) / 100))
    <b>* MenagerieStuff(&quot;SumCostReduxMena&quot;, t, 0)</b>
    * (
        1
        / (
            1
            + Summoning(&quot;SummUpgBonus&quot;, 75, 0)
            * max(0, save.PixelHelperActor[24].ActorEvents_623._GenINFO[170]) / 100
        )
    )
    * CustomLists.SummonUPG[floor(t)][4]
    * pow(
        CustomLists.SummonUPG[floor(t)][5],
        save.Summon[0][floor(t)]
    )
</pre>

</details>

### `VaultKillzTotal`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 8 unchanged lines
        i = cache.DNSM
        temp = CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0] - save.KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
        i.VaultKillzDN4 = temp
        <s>r = len(</s>s = keys(save.PlayerDATABASE)
        <b>r = len(s</b>)
        u = 0
        while u &lt; r:
            temp = s[u++]
… 34 unchanged lines
    temp = CustomLists.MapDetails[101 = VaultKillzTotal][0][0] - save.KillsLeft2Advance[101][0]
    i.VaultKillzDN4 = temp
    i = save.PlayerDATABASE
    <s>r = len(</s>s = keys(i)
    <b>r = len(s</b>)
    u = 0
    while u &lt; r:
        temp = s[u++]
… 9 unchanged lines
</pre>

</details>
