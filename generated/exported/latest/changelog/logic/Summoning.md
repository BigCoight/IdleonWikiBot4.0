# Summoning

1.21 → 1.22. *4 changed.*

### `RibbonBonus`

- **Added** `+ floor(t / 20) * JellyOperation("RoG_BonusQTY", 60, 0)`

<details><summary>the whole rule</summary>

<pre>
return 1 + (
    floor(5 * t + floor(t / 2) * (4 + 6.5 * floor(t / 5)))
    + floor(t / 4) * (GetSetBonus(&quot;EMPEROR_SET&quot;, &quot;Bonus&quot;, 0, 0) / 4)
    + floor(t / 10) * Dreamstuff(&quot;CloudBonus&quot;, 73)
    <b>+ floor(t / 20) * JellyOperation(&quot;RoG_BonusQTY&quot;, 60, 0)</b>
) / 100
</pre>

</details>

### `RooCatchFishQTY`

- **Added** JellyOperation("RoG_BonusQTY", 20, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 20, 0) / 100)`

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
    * (1 + Holes(&quot;GambitBonuses&quot;, 8, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 20, 0) / 100)</b>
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

### `RooCatchREQ_T`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return 1
    / (1 + 0.05 * save.OptionsListAccount[301]) * 1800
    * (
        1
        / max(
            1,
            Summoning(&quot;RooRESETbon&quot;, 4, 0)
            <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 39, 0) / 100</b>)
        )
    <b>)</b>
    * (1 / (1 + 2 * Summoning(&quot;RooMegafeather&quot;, 4, 0)))
    * (1 / (1 + 2 * Summoning(&quot;RooMegafeather&quot;, 7, 0)))
</pre>

</details>

### `UpgCost`

- **Added** JellyOperation("RoG_BonusQTY", 27, 0), as a percentage reduction
  <br>`* 1 / (1 + JellyOperation("RoG_BonusQTY", 27, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return 1
    / (
        1
        + getbonus2(1, 595, -1)
        * max(0, floor(cache.DNSM.CalcTalentMAP[595] / 100)) / 100
    )
    * (1 / (1 + Summoning(&quot;SummUpgBonus&quot;, 49, 0) / 100))
    <b>* (1 / (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 27, 0) / 100))</b>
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
