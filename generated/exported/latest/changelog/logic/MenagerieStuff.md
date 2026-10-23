# MenagerieStuff

1.23b → 1.24. *1 added, 8 changed.*

**New rules (1):** `OmniJadeDailyLVs`

### `BlackStarsOwned`

- **Added** Summoning("EventShopOwned", 60, 0), additive
  <br>`+ Summoning("EventShopOwned", 60, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    MenagerieStuff(&quot;BoostQTY&quot;, 2, 0)
    + 4 * Thingies(&quot;Have_ban_m&quot;, 0, 0)
    <b>+ Summoning(&quot;EventShopOwned&quot;, 60, 0)</b>
)
</pre>

</details>

### `JellyOpDoublersOwned`

- **Added** Companions 149 (Ancientfish), additive
  <br>`+ Companions(149 = Ancientfish)`

<details><summary>the whole rule</summary>

<pre>
return round(
    MenagerieStuff(&quot;BoostQTY&quot;, 12, 0)
    + 3 * Thingies(&quot;Have_ban_l&quot;, 0, 0)
    <b>+ Companions(149 = Ancientfish)</b>
)
</pre>

</details>

### `LumiGainRate`

- **Added** `Summoning("EventShopOwned", 62, 0)`, adding 50 when on
  <br>`+ 50 * Summoning("EventShopOwned", 62, 0)`
- **Added** Companions 116 (Maccie), additive
  <br>`+ Companions(116 = Maccie)`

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
            <b>+ 50 * Summoning(&quot;EventShopOwned&quot;, 62, 0)</b>
            <b>+ Companions(116 = Maccie)</b>
        ) / 100
    ) else 0
</pre>

</details>

### `MineheadDoublersOwned`

- **Added** Companions 149 (Ancientfish), additive
  <br>`+ Companions(149 = Ancientfish)`

<details><summary>the whole rule</summary>

<pre>
return round(
    MenagerieStuff(&quot;BoostQTY&quot;, 8, 0)
    + 3 * Thingies(&quot;Have_ban_l&quot;, 0, 0)
    <b>+ Companions(149 = Ancientfish)</b>
)
</pre>

</details>

### `NightmarinerBon`

- **Added** a gate: only when `MenagerieStuff("UnlockOwned", 13, 0) == 1`; otherwise `1`
  <br>`if MenagerieStuff("UnlockOwned", 13, 0) == 1 then`

<details><summary>the whole rule</summary>

<pre>
return <b>if MenagerieStuff(&quot;UnlockOwned&quot;, 13, 0) == 1 then</b> if t == 0
    then max(
        1, 1
        + MenagerieStuff(&quot;NightmarinerTotLV&quot;, 0, 0)
        / (MenagerieStuff(&quot;NightmarinerTotLV&quot;, 0, 0) + 10000) * 1999
    )
    else max(
        1, 1
        + MenagerieStuff(&quot;NightmarinerTotLV&quot;, 0, 0)
        / (MenagerieStuff(&quot;NightmarinerTotLV&quot;, 0, 0) + 10000) * 499
    ) <b>else 1</b>
</pre>

</details>

### `OmniJadeLeft`

- **Added** Companions 173 (Pipsqueak), additive
  <br>`+ Companions(173 = Pipsqueak)`

<details><summary>the whole rule</summary>

<pre>
i = round(
    Ninja(&quot;NLbonuses&quot;, 31, 0)
    <b>+ Companions(173 = Pipsqueak</b>)
<b>)</b>
cache.DNSM.MenageDN = i
for i in range(17):
    cache.DNSM.MenageDN -= min(1, save.Menagerie[6][i])
return round(cache.DNSM.MenageDN)
</pre>

</details>

### `OrganicLabelOwned`

- **Added** `Summoning("EventShopOwned", 61, 0)`, adding 5 when on
  <br>`+ 5 * Summoning("EventShopOwned", 61, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    MenagerieStuff(&quot;BoostQTY&quot;, 6, 0) <b>+ 5</b>
    <b>* Summoning(&quot;EventShopOwned&quot;, 61, 0</b>)
<b>)</b>
</pre>

</details>

### `SushiDoublersOwned`

- **Added** Companions 149 (Ancientfish), additive
  <br>`+ Companions(149 = Ancientfish)`

<details><summary>the whole rule</summary>

<pre>
return round(
    MenagerieStuff(&quot;BoostQTY&quot;, 10, 0)
    + 3 * Thingies(&quot;Have_ban_l&quot;, 0, 0)
    <b>+ Companions(149 = Ancientfish)</b>
)
</pre>

</details>
