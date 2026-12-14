# Summoning

1.25 → 1.26. *2 changed.*

### `AllMasterclassDropz`

- **Added** OreMunch("UpgBonus", 1, 4), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 1, 4) / 100)`

<details><summary>the whole rule</summary>

<pre>
return max(1, RandomEvent(&quot;KillroyBonuses&quot;, 4, 0))
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 49, 0) / 100)
    * (1 + cache.DNSM.AlchVials[&quot;7masta&quot;] / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 1, 4) / 100)</b>
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 4, 0) / 100)
    * (1 + Companions(38 = Balloonfish))
    * (1 + EtcBonus(&quot;101&quot; = % MASTERCLASS DROPS) / 100)
    * (1 + EtcBonus(&quot;106&quot; = % BONUS MC DROPS) / 100)
    * (1 + min(RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;fm_rat&quot;), 25) / 100)
</pre>

</details>

### `RooCatchFishQTY`

- **Added** OreMunch("UpgBonus", 4, 2), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 4, 2) / 100)`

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
    * (1 + 3 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 7 = 4X POPPY FISH GAINS, 0))
    * (1 + Holes(&quot;GambitBonuses&quot;, 8, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 4, 2) / 100)</b>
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
