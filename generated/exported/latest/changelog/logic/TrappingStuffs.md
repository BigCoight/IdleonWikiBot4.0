# TrappingStuffs

1.22 → 1.23. *3 changed.*

### `NumOfTrapsPlaceable`

- **Removed** `str(save.EquipmentOrder[1][4]), t[e].ID`

<details><summary>the whole rule</summary>

<pre>
return if t == -33
    then if save.CauldronInfo[1][11] &gt; 0.5
    then min(1, ceil(save.CauldronInfo[1][11] / 1000)) else 0
    else if save.CauldronInfo[1][11] &gt; 0.5
    then (
        t = save.ItemDefinitionsGET,
        e = str(save.EquipmentOrder[1][4]), 1 + t[e].ID
    )
    else <b>(</b>
        t = <s>str(save.EquipmentOrder[1][4]), t[e].ID</s>save.ItemDefinitionsGET,
        e = str(save.EquipmentOrder[1][4]), t[e].ID
    <b>)</b>
</pre>

</details>

### `RareBonusOnOpenMULTI`

- **Added** MenagerieStuff("BoostQTY", 13, 0), as a percentage bonus
  <br>`* (1 + MenagerieStuff("BoostQTY", 13, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return <b>(</b>1 + Summoning2(&quot;MeritocBonusz&quot;, 4, 0) / 100<b>)</b>
    <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 13, 0) / 100)</b>
</pre>

</details>

### `TotalQTY`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return if (1 + MealBonus(&quot;Critter&quot;) / 100)
    * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
    * (1 + ArcadeBonus(23 = <i>}x</i> Trapping Critters) / 100)
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 50, 0) / 100)
    * TrappingStuffs(&quot;BaseQTY&quot;, 1)
    * (
… 9 unchanged lines
    * TrappingStuffs(&quot;TrapQtyBonus&quot;, 0) &gt; 1000000
    then (1 + MealBonus(&quot;Critter&quot;) / 100)
    * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
    * (1 + ArcadeBonus(23 = <i>}x</i> Trapping Critters) / 100)
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 50, 0) / 100)
    * TrappingStuffs(&quot;BaseQTY&quot;, 1)
    * (
… 10 unchanged lines
    else floor(
        (1 + MealBonus(&quot;Critter&quot;) / 100)
        * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
        * (1 + ArcadeBonus(23 = <i>}x</i> Trapping Critters) / 100)
        * (1 + Summoning(&quot;VaultUpgBonus&quot;, 50, 0) / 100)
        * TrappingStuffs(&quot;BaseQTY&quot;, 1)
        * (
… 11 unchanged lines
</pre>

</details>
