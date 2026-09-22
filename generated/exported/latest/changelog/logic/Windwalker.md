# Windwalker

1.21 → 1.22. *2 changed.*

### `StampDoubler`

- **Added** `+ JellyOperation("RoG_BonusQTY", 50, 0) / 100`

<details><summary>the whole rule</summary>

<pre>
return 100 + (
    AtomCollider(&quot;AtomBonuses&quot;, 12, 0)
    + (
        Ninja(&quot;PristineBon&quot;, 20, 0)
        + Windwalker(&quot;CompassBonus&quot;, 76, 0)
        + GetSetBonus(&quot;EMPEROR_SET&quot;, &quot;Bonus&quot;, 0, 0)
        + 20 * Summoning(&quot;EventShopOwned&quot;, 18, 0)
        + GamingStatType(&quot;PaletteBonus&quot;, 23, 0)
        + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 49, 0)
        + round(save.Spelunk[4][3])
    )
    + Thingies(&quot;LegendPTS_bonus&quot;, 36, 0)
    + SushiStuff(&quot;RoG_BonusQTY&quot;, 17, 0)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 50, 0) / 100</b>
)
</pre>

</details>

### `TempestMultishotPCT`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>min(</b>
    <b>800,</b> Windwalker(&quot;CompassBonus&quot;, 18, 0)
    + <s>(</s>Windwalker(&quot;CompassBonus&quot;, 125, 0)
    + Windwalker(&quot;CompassBonus&quot;, 73, 0)
    + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker(&quot;CompassUpgTotal&quot;, 0, 0) / 100)
)
</pre>

</details>
