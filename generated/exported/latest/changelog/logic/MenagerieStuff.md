# MenagerieStuff

1.25 → 1.26. *2 changed.*

### `LumiGainRate`

- **Added** OreMunch("UpgBonus", 3, 4), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 3, 4) / 100)`

<details><summary>the whole rule</summary>

<pre>
return if save.Menagerie[0][2] &gt; 0 then 10
    * (1 + Thingies(&quot;CoralKidUpgBonus&quot;, 10, 0) / 100)
    * (1 + min(0.25, GamingStatType(&quot;SuperBitType&quot;, 69, 0)))
    * (1 + ArcadeBonus(73 = }x hourly Lumi Gain) / 100)
    * (1 + 10 * Ninja(&quot;EmporiumBonus&quot;, 47, 0) / 100)
    * (
        1
        + MenagerieStuff(&quot;BoostQTY&quot;, 1, 0)
        * save.Menagerie[0][2] / 100
    )
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 165, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 3, 4) / 100)</b>
    * (1 + Thingies(&quot;Have_ban_k&quot;, 0, 0))
    * (1 + 2 * Thingies(&quot;Have_ban_l&quot;, 0, 0))
    * (1 + 2 * Thingies(&quot;Have_ban_m&quot;, 0, 0))
    * (
        1
        + (
            MenagerieStuff(&quot;PinkJellyBonus&quot;, 0, 0)
            + 25 * Thingies(&quot;ClamWorkBonus&quot;, 8, 0)
            + 10 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 4 = +10% HOURLY LUMI GAINS, 0)
            + 25 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 14 = +25% HOURLY LUMI GAINS, 0)
            + MenagerieStuff(&quot;ConstBuildBONUSES&quot;, 3, 0)
            + AtomCollider(&quot;AtomBonuses&quot;, 16, 0)
            + Thingies(&quot;ZenithMarketBonus&quot;, 11, 0)
            + Thingies(&quot;DancingCoralBonus&quot;, 6, 0)
            + cache.DNSM.AlchVials[&quot;7lumiadd&quot;]
            + ResearchStuff(&quot;Grid_Bonus&quot;, 164, 0)
            + min(5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b10&quot;), 50)
            + 50 * Summoning(&quot;EventShopOwned&quot;, 62, 0)
            + Companions(116 = Maccie)
        ) / 100
    ) else 0
</pre>

</details>

### `MissionProg`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 36 unchanged lines
    then round(Stuff2(&quot;SumStoneBossTOT&quot;, 0, 0)) else if t == 30
    then WorkbenchStuff(&quot;OverkillQTY&quot;, 7, 0) else if t == 31
    then round(Stuff2(&quot;SigilLvTOT&quot;, 0, 0)) else if t == 32
    then Stuff2(&quot;PrimeKillroyTOT&quot;, 0, 0) else <b>if t == 33</b>
    <b>then save.OptionsListAccount[670] else</b> 0
</pre>

</details>
