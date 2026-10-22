# Spelunk

1.23b → 1.24. *1 changed.*

### `SpelunkingExpMulti`

- **Moved** RandomEvent("KillroyBonuses", 5, 0), no longer 5, 0), additive; now 5, 0), as a multiplier, floored at 1
  <br>`+ RandomEvent("KillroyBonuses", 5, 0)  ->  * max(1, RandomEvent("KillroyBonuses", 5, 0))`

<details><summary>the whole rule</summary>

<pre>
return max(
    1,
    Holes(&quot;GambitBonuses&quot;, 14, 0) / 100
    + (
        1
        + (
            25 * RiftStuff(&quot;RiftSkillBonus,18&quot;, 0)
            + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 47, 0)
            + CardBonus(97 = +{% Spelunking EXP)
            + Spelunk(&quot;ChapterBonus&quot;, 1, 1)
            + Spelunk(&quot;ChapterBonus&quot;, 6, 0)
            + Spelunk(&quot;ChapterBonus&quot;, 3, 1)
        ) / 100
    )
    * (
        1
        + (
            <s>RandomEvent(&quot;KillroyBonuses&quot;, 5, 0)</s>
            <s>+</s>ArcadeBonus(56 = +{% Spelunk XP multi)
            + Spelunk(&quot;ShopUpgBonus&quot;, 59, 0)
        ) / 100
    )
    <b>* max(1, RandomEvent(&quot;KillroyBonuses&quot;, 5, 0))</b>
    * SkillStats(&quot;AllSkillxpMULTI&quot;)
    * (
        1
        + (
            Spelunk(&quot;ShopUpgBonus&quot;, 45, 0)
            + GoldFoodBonuses(&quot;SpelunkEXPz&quot;)
            + cache.DNSM.MealBonusesS.SplkExp
            + StampBonus(&quot;spelunkxp&quot;)
            + ArbitraryCode(&quot;StatueBonusGiven30&quot;)
        ) / 100
    )
    * (1 + SkillStats(&quot;AllSkillxpz&quot;) / 10 / 100)
    * max(1, getbonus2(2, 236, -1))
    * (1 + min(1, GetSetBonus(&quot;PREHISTORIC_SET&quot;, &quot;Bonus&quot;, 0, 0) / 100))
)
</pre>

</details>
