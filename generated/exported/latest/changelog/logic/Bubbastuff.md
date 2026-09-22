# Bubbastuff

1.21 → 1.22. *1 changed.*

### `MeatsliceRate`

- **Added** JellyOperation("RoG_BonusQTY", 58, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 58, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    Bubbastuff(&quot;TotUpgBonus&quot;, 0, 0)
    + Bubbastuff(&quot;TotUpgBonus&quot;, 7, 0)
    + Bubbastuff(&quot;TotUpgBonus&quot;, 23, 0)
)
    * (
        1
        + (
            Bubbastuff(&quot;TotUpgBonus&quot;, 2, 0)
            + Bubbastuff(&quot;TotUpgBonus&quot;, 11, 0)
            + Bubbastuff(&quot;TotUpgBonus&quot;, 19, 0)
            + Bubbastuff(&quot;TotUpgBonus&quot;, 24, 0) * getLOG(save.OptionsListAccount[267])
        ) / 100
    )
    * Bubbastuff(&quot;HappinessBonus&quot;, 0, 0)
    * Bubbastuff(&quot;Dice_Multi&quot;, 0, 0)
    * Bubbastuff(&quot;SmokeMeat_Multi&quot;, 0, 0)
    * (1 + Bubbastuff(&quot;CharismaBonus&quot;, 0, 0) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 39, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 58, 0) / 100)</b>
    * (
        1
        + Bubbastuff(&quot;MegafleshOwned&quot;, 0, 0)
        * Bubbastuff(&quot;TotalQTYofLVs&quot;, 0, 0) / 100
    )
    * (1 + Bubbastuff(&quot;GiftPassiveBonus&quot;, 0, 999) / 100)
    * Bubbastuff(&quot;SpareCoins_Multi&quot;, 0, 0)
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 65, 0) / 100)
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 2, 18) / 100)
</pre>

</details>
