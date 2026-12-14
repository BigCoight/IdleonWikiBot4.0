# Summoning2

1.25 → 1.26. *3 changed.*

### `ExpRateCook`

- **Added** OreMunch("UpgBonus", 2, 3), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 2, 3) / 100)`

<details><summary>the whole rule</summary>

<pre>
return 2
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 0, 99) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 1, 99) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 2, 99) / 100)
    * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 21, 0) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 4, 99) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 190, 0) / 100)
    * (1 + 40 * GamingStatType(&quot;SuperBitType&quot;, 68, 0) / 100)
    * (1 + Summoning2(&quot;BonusAmountcook&quot;, 5, 99) / 100)
    * (1 + 2 * Companions(87 = Rift Spooker))
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 2, 17) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 2, 3) / 100)</b>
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

### `OwlFeatherRate`

- **Added** OreMunch("UpgBonus", 4, 2), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 4, 2) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + 9 * Summoning(&quot;OwlMegafeather&quot;, 0, 0))
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 0, 18) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 4, 2) / 100)</b>
    * (1 + 4 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 1 = 5X ORION FEATHER GAINS, 0))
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

### `SummRockEssGen`

- **Added** OreMunch("UpgBonus", 3, 3), as a percentage bonus, in `cache.DNSM.SumAllEss`; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 3, 3) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 7 unchanged lines
) / 100
cache.DNSM.SumAllEss = (1 + Summoning(&quot;WinBonus&quot;, 5, 0) / 100)
    * (1 + Holes(&quot;LampBonuses&quot;, 2, 2) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 3, 3) / 100)</b>
    * (1 + Holes(&quot;GambitBonuses&quot;, 5, 0) / 100)
    * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 14, 0) / 100)
    * pow(1.4, save.GemItemsPurchased[137])
… 157 unchanged lines
</pre>

</details>
