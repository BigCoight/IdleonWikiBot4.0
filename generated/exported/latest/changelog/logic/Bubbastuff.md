# Bubbastuff

1.23b → 1.24. *2 changed.*

### `MeatsliceRate`

- **Added** `Summoning("EventShopOwned", 58, 0)`, a factor of ×3 when on
  <br>`* (1 + 2 * Summoning("EventShopOwned", 58, 0))`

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
    <b>* (1 + 2 * Summoning(&quot;EventShopOwned&quot;, 58, 0))</b>
    * Bubbastuff(&quot;Dice_Multi&quot;, 0, 0)
    * Bubbastuff(&quot;SmokeMeat_Multi&quot;, 0, 0)
    * (1 + Bubbastuff(&quot;CharismaBonus&quot;, 0, 0) / 100)
    * (1 + 2 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 10 = 3X BUBBA MEAT GAINS, 0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 39, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 58, 0) / 100)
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

### `UpgCost`

- **Added** Summoning("EventShopOwned", 58, 0), as a reduction
  <br>`* (1 / (1 + Summoning("EventShopOwned", 58, 0)))`

<details><summary>the whole rule</summary>

<pre>
return 1
    / (1 + Minehead(&quot;BonusQTY&quot;, 5, 0) / 100)
    * (1 / (1 + Bubbastuff(&quot;TotUpgBonus&quot;, 4, 0) / 100))
    * (1 / (1 + Bubbastuff(&quot;TotUpgBonus&quot;, 18, 0) / 100))
    <b>* (1 / (1 + Summoning(&quot;EventShopOwned&quot;, 58, 0)))</b>
    * MenagerieStuff(&quot;BubbaCheapener&quot;, t, 0)
    * (1 / (1 + Bubbastuff(&quot;TotUpgBonus&quot;, 26, 0) / 100))
    * (1 / (1 + Bubbastuff(&quot;CharismaBonus&quot;, 1, 0) / 100))
    * (
        pow(t + 1, 2)
        * save.Bubba[1][floor(t)] + pow(2.4 + t / 3.65, t)
        * pow(
            CustomLists.BubbaUpg[floor(t)][2],
            save.Bubba[1][floor(t)]
        )
    )
    * CustomLists.BubbaUpg[floor(t)][1]
</pre>

</details>
