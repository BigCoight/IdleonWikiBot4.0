# CookingR

1.22 → 1.23. *2 changed.*

### `CookingMealMaxLVlol`

- **Added** MenagerieStuff("UnlockOwned", 20, 0), additive, 10 per unit
  <br>`+ 10 * MenagerieStuff("UnlockOwned", 20, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    30
    + Sailing(&quot;ArtifactBonus&quot;, 17, 0)
    + 10 * Ninja(&quot;EmporiumBonus&quot;, 20, 0)
    + (
        10
        * Ninja(&quot;EmporiumBonus&quot;, 21, 0) + 30
        * Spelunk(&quot;DoWeHaveLoreN1&quot;, 5, 0)
    )
    + min(20, Summoning(&quot;GrimoireUpgBonus&quot;, 26, 0))
    <b>+ 10 * MenagerieStuff(&quot;UnlockOwned&quot;, 20, 0)</b>
)
</pre>

</details>

### `CookingSPEED`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 5 unchanged lines
    * max(1, FarmingStuffs(&quot;CropSCbonus&quot;, 3, 0))
    * max(1, TalentEnh(146 = APOCALYPSE CHOW))
    * (1 + Summoning(&quot;EventShopOwned&quot;, 53, 0))
    <b>* (1 + 9 * Thingies(&quot;ClamWorkBonus&quot;, 10, 0))</b>
    * (1 + cache.DNSM.CookinzzDN1)
    * (1 + Summoning(&quot;VotingBonusz&quot;, 13, 0) / 100)
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 54, 0) / 100)
… 7 unchanged lines
    * (1 + GamingStatType(&quot;MSA_Bonus&quot;, 1, 0) / 100)
    * (1 + save.Cooking[floor(t)][6] / 10)
    * (1 + Sailing(&quot;ArtifactBonus&quot;, 13, 0) / 100)
    <b>* (</b>
        <b>9 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 5, 0)</b>
        <b>+ 20 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 12, 0) + 1</b>
    <b>)</b>
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 7, 0) / 100)
    * (1 + ArcadeBonus(28 = <i>}x Cooking Speed</i>) / 100)
    * (1 + cache.DNSM.AlchVials[&quot;6turtle&quot;] / 100)
    * (1 + cache.DNSM.AlchVials.MealCook / 100)
    * (
… 6 unchanged lines
    * (1 + MealBonus(&quot;Mcook&quot;) / 100)
    * (1 + cache.DNSM.StarSigns[58] / 100)
    * (1 + Summoning(&quot;WinBonus&quot;, 15, 0) / 100)
    <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 4, 0) / 100)</b>
    * (1 + Holes(&quot;MonumentROGbonuses&quot;, 0, 2) / 100)
    * max(1, Holes(&quot;B_UPG&quot;, 56, 0))
    * (1 + 5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w6c1&quot;) / 100)
… 26 unchanged lines
</pre>

</details>
