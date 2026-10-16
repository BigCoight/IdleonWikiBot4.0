# Bubbastuff

1.22 → 1.23. *4 changed.*

### `BubbaRoG_Bonuses`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.Bubba_RoG_all</i> = 20
    * Bubbastuff(&quot;MegafleshOwned&quot;, 1, 0) + (20 * Bubbastuff(&quot;MegafleshOwned&quot;, 3, 0) + <b>(</b>20 * Bubbastuff(&quot;MegafleshOwned&quot;, 6, 0) + <b>(</b>20 * Bubbastuff(&quot;MegafleshOwned&quot;, 9, 0) + 20 * Bubbastuff(&quot;MegafleshOwned&quot;, 11, 0))<i>))</i>
<i>return</i> max(
    0,
    (1 + cache.DNSM.Bubba_RoG_all / 100)
    * (1 + Companions(51 = Santas Little Helper))
    * CustomLists.Spelunky[33 = Bubbastuff][round(t)]
    * ceil((save.Bubba[1][3] - (t - 1)) / 7)
)
<s>)</s>
</pre>

</details>

### `MeatsliceRate`

- **Added** Breeding("PetArenaCrucBonus", "0", 10, 0), as a multiplier, 2 per unit
  <br>`* (1 + 2 * Breeding("PetArenaCrucBonus", "0", 10, 0))`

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
    <b>* (1 + 2 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 10, 0))</b>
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

### `SpareCoins_FoundOne`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if randomFloat() &lt; 0.001 * (1 + Bubbastuff(&quot;MegafleshOwned&quot;, 10, 0))<i>:</i>
    save.Bubba[0][12 = Spare coins 4] +<b>=</b> Bubbastuff(&quot;SpareCoins_QTYfound&quot;, 0, 0)
<i>elif</i> randomFloat() &lt; 0.02 * (1 + Bubbastuff(&quot;MegafleshOwned&quot;, 10, 0))<i>:</i>
    save.Bubba[0][11 = Spare coins 3] +<b>=</b> Bubbastuff(&quot;SpareCoins_QTYfound&quot;, 0, 0)
<i>elif</i> randomFloat() &lt; 0.25 * (1 + Bubbastuff(&quot;MegafleshOwned&quot;, 10, 0))<i>:</i>
    save.Bubba[0][10 = Spare coins 2] +<b>=</b> Bubbastuff(&quot;SpareCoins_QTYfound&quot;, 0, 0)
else<i>:</i>
    save.Bubba[0][9 = Spare coins 1] +<b>=</b> Bubbastuff(&quot;SpareCoins_QTYfound&quot;, 0, 0)
<i>return</i> 0<s>)</s>
</pre>

</details>

### `UpgCost`

- **Added** MenagerieStuff("BubbaCheapener", t, 0), multiplicative
  <br>`* MenagerieStuff("BubbaCheapener", t, 0)`

<details><summary>the whole rule</summary>

<pre>
return 1
    / (1 + Minehead(&quot;BonusQTY&quot;, 5, 0) / 100)
    * (1 / (1 + Bubbastuff(&quot;TotUpgBonus&quot;, 4, 0) / 100))
    * (1 / (1 + Bubbastuff(&quot;TotUpgBonus&quot;, 18, 0) / 100))
    <b>* MenagerieStuff(&quot;BubbaCheapener&quot;, t, 0)</b>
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
