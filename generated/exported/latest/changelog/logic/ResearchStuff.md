# ResearchStuff

1.23b → 1.24. *2 changed.*

### `Grid_PTSearned`

- **Added** Summoning("EventShopOwned", 64, 0), additive
  <br>`+ Summoning("EventShopOwned", 64, 0)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    save.Lv0[20]
    + 10 * Companions(153 = Rift Stalker)
    + 5 * CompLV2(153)
    + (
        SushiStuff(&quot;RoG_BonusQTY&quot;, 3, 0)
        + SushiStuff(&quot;RoG_BonusQTY&quot;, 13, 0)
        + min(10, round(save.Sailing[3][37]))
        + save.Tasks[2][6][3]
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 4, 0)
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 57, 0)
        + 5 * Thingies(&quot;Have_ban_k&quot;, 0, 0)
        <b>+ Summoning(&quot;EventShopOwned&quot;, 64, 0)</b>
    )
    + floor(save.Lv0[20] / 10) * round(1 + (min(1, floor(save.Lv0[20] / 60)) + ResearchStuff(&quot;Grid_Bonus&quot;, 50, 1)))
)
</pre>

</details>

### `ResearchEXPmulti`

- **Retuned** RandomEvent("KillroyBonuses", 5, 0), no longer as a percentage bonus; now as a multiplier, floored at 1
  <br>`1 + RandomEvent("KillroyBonuses", 5, 0) / 100  ->  max(1, RandomEvent("KillroyBonuses", 5, 0))`
- **Retuned** a constant, 0.15 becomes 0.5: the rate is 0.15 → 0.5 per unit of `CompLV2(54)`, a buff
  <br>`0.15  ->  0.5`
- **Added** EtcBonus "108" (% RESEARCH EXP), as a percentage bonus, held between x1 and x15
  <br>`* max(1, min(15, 1 + EtcBonus("108" =% RESEARCH EXP) / 100))`

<details><summary>the whole rule</summary>

<pre>
… 26 unchanged lines
    ) / 100
)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 70, 0) / 100)
    <b>* max(1, min(15, 1 + EtcBonus(&quot;108&quot; = % RESEARCH EXP) / 100))</b>
    * (1 + FarmingStuffs(&quot;StickerBonus&quot;, 1, 100) / 100)
    * (1 + 0.25 * Thingies(&quot;ClamWorkBonus&quot;, 9, 0))
    * (1 + 3 * save.Dream[14] / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 0, 0) / 100)
    * (1 + ArcadeBonus(63 = }x Research XP) / 100)
    * <b>max</b>(1<i>,</i> RandomEvent(&quot;KillroyBonuses&quot;, 5, 0)<s>/ 100</s>)
    * max(
        1,
        (1 + Companions(52 = Jellofish))
        * (
            1
            + Companions(153 = Rift Stalker)
            + CompLV2(153)
        )
        * (1 + <i>0.5</i> * CompLV2(54))
    )
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 0, 0) / 100)
    * (1 + Holes2(&quot;Cglunko_upgBon&quot;, 11, 0) / 100)
… 7 unchanged lines
</pre>

</details>
