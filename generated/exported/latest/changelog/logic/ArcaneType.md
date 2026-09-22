# ArcaneType

1.21 → 1.22. *1 changed.*

### `PrismaBonusMult`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return min(
    4, 2
    + (
        ArcaneType(&quot;ArcaneUpgBonus&quot;, 45, 0)
        + (
            ArcadeBonus(54 = +{% Prisma Bonuses)
            + <b>(</b>
                SushiStuff(&quot;RoG_BonusQTY&quot;, 23, 0)
                <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 36, 0)</b>
            <b>)</b>
            + Thingies(&quot;HaveW6Trophy&quot;, 0, 0)
            + GamingStatType(&quot;PaletteBonus&quot;, 28, 0)
            + 0.2 * Labb(&quot;TotalPurpleSigils&quot;, &quot;0&quot;, 0, 0)
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 48, 0)
        )
        + Thingies(&quot;LegendPTS_bonus&quot;, 36, 0)
        + 50 * Companions(88 = Rift Hivemind)
    ) / 100
)
</pre>

</details>
