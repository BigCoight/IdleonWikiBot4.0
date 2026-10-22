# ArcaneType

1.23b → 1.24. *1 changed.*

### `PrismaBonusMult`

- **Retuned** a constant, 4 becomes 5
  <br>`4  ->  5`

<details><summary>the whole rule</summary>

<pre>
return min(
    <i>5</i>, 2
    + (
        ArcaneType(&quot;ArcaneUpgBonus&quot;, 45, 0)
        + (
            ArcadeBonus(54 = +{% Prisma Bonuses)
            + (
                SushiStuff(&quot;RoG_BonusQTY&quot;, 23, 0)
                + JellyOperation(&quot;RoG_BonusQTY&quot;, 36, 0)
            )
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
