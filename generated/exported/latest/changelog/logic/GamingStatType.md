# GamingStatType

1.21 → 1.22. *1 changed.*

### `RatCrownOdds`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return min(
    1, 0.05
    * (1 + 0.5 * GamingStatType(&quot;SuperBitType&quot;, 60, 0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 31, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 42, 0) / 100)</b>
    * (1 + (GamingStatType(&quot;RatShopBonuses&quot;, 2, 0) + (save.GamingSprout[33][0] + ArcadeBonus(65 = +{% New Crown Chance))) / 100) * pow(1.5, t)
)
</pre>

</details>
