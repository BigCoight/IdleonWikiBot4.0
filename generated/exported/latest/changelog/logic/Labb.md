# Labb

1.22 → 1.23. *2 changed.*

### `Dist`

- **Removed** `Labb_value = Labb("BonusLineWidth", "0", i, 0) + Breeding("ShinyBonusS", "Nah", 19, -1)`
- **Removed** Labb_value, additive
  <br>`+ Labb_value`
- **Added** Labb("BonusLineWidth", "0", i, 0), additive
  <br>`+ Labb("BonusLineWidth", "0", i, 0)`
- **Added** Breeding("ShinyBonusS", "Nah", 19, -1), additive
  <br>`+ Breeding("ShinyBonusS", "Nah", 19, -1)`

<details><summary>the whole rule</summary>

<pre>
<s>Labb_value = Labb(&quot;BonusLineWidth&quot;, &quot;0&quot;, i, 0) + Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 19, -1)</s>
MealBonus_value = MealBonus(&quot;PxLine&quot;) + min(2 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Crystal3&quot;), 50)
Breeding_value = 20 * Breeding(&quot;PetArenaBonus&quot;, &quot;0&quot;, 13, 0)<s>+ Labb_value</s>
if &quot;Gem&quot; == t:
    return if i == 9 or i == 19 then 80 else if i == 21 or i == 22 or i == 23 then 100
        else floor(
… 44 unchanged lines
                Labb(&quot;BubonicPurple&quot;, &quot;0&quot;, i, 0)
                + MealBonus(&quot;LinePct&quot;)
                + chipBonuses(&quot;linewidth&quot;) + Breeding_value
                <b>+ Labb(&quot;BonusLineWidth&quot;, &quot;0&quot;, i, 0)</b>
                <b>+ Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 19, -1)</b>
            ) / 100
        )
    )
… 11 unchanged lines
                Labb(&quot;BubonicPurple&quot;, &quot;0&quot;, i, 0)
                + MealBonus(&quot;LinePct&quot;)
                + cache.DNSM.LabzzDist2 * CustomLists.ChipDesc[6 = Dist][11] + Breeding_value
                <b>+ Labb(&quot;BonusLineWidth&quot;, &quot;0&quot;, i, 0)</b>
                <b>+ Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 19, -1)</b>
            ) / 100
        )
    )
… 4 unchanged lines
        + (
            Labb(&quot;BubonicPurple&quot;, &quot;0&quot;, i, 0)
            + MealBonus(&quot;LinePct&quot;) + Breeding_value
            <b>+ Labb(&quot;BonusLineWidth&quot;, &quot;0&quot;, i, 0)</b>
            <b>+ Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 19, -1)</b>
        ) / 100
    )
)
</pre>

</details>

### `SigilBonusSpeed`

- **Retuned** `+{%  ->  }x`
- **Retuned** `Speed  ->  EXP gains`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        AchieveStatus(112 = Vial Junkee)
        + Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 12, 0)
        + 20 * save.GemItemsPurchased[110]
        + cache.DNSM.AlchVials.SigSpd
        + StampBonus(&quot;SigilCharge&quot;)
    ) / 100
)
    * (1 + Summoning(&quot;WinBonus&quot;, 7, 0) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 41, 0) / 100)
    * (1 + ArcadeBonus(43 = <i>}x</i> Sigil <i>EXP gains</i>) / 100)
    * (1 + cache.DNSM.AlchVials[&quot;6turtle&quot;] / 100)
    * (1 + Summoning(&quot;VotingBonusz&quot;, 17, 0) / 100)
    * (1 + GamingStatType(&quot;PaletteBonus&quot;, 20, 0) / 100)
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 31, 0) / 100)
</pre>

</details>
