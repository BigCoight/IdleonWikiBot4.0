# WorshipStuff

1.22 → 1.23. *1 changed.*

### `SoulRewards`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return floor(
    5
    * (1 + WorshipStuff(&quot;EfficiencyBonusQTY&quot;, 0) / 100)
    * WorshipStuff(&quot;WaveMultiplier&quot;, 0)
    * (
        1
        + (
            TotalFoodBonuses(&quot;WorshipSoulBoosts&quot;)
            + GetSetBonus(&quot;DEMENTIA_SET&quot;, &quot;Bonus&quot;, 0, 0)
            + Bubbastuff(&quot;BubbaRoG_Bonuses&quot;, 3, 0)
        ) / 100
    )
    * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
    * (1 + ArcadeBonus(24 = <i>}x</i> Worship Souls) / 100)
    * (1 + Summoning(&quot;VaultUpgBonus&quot;, 50, 0) / 100)
)
</pre>

</details>
