# ExpMulti

1.26 → 1.27. *1 changed.*

### `ExpMulti`

- **Moved** StampBonus("classxp"), no longer additive; now as a percentage bonus
  <br>`+ StampBonus("classxp")  ->  * (1 + StampBonus("classxp") / 100)`
- **Added** RunCodeOfTypeXforThingY("CardLv", "xmasEvent5"), additive, 2 per unit, in the branch for `e == 0`, `t.ExpGainLUK6`
  <br>`+ 2 * RunCodeOfTypeXforThingY("CardLv", "xmasEvent5")`

<details><summary>the whole rule</summary>

<pre>
… 125 unchanged lines
        * (1 + CardSetBonuses(0 = {% EXP if below Lv 50, &quot;12&quot;) / 100)
        * (1 + Bubbastuff(&quot;BubbaRoG_Bonuses&quot;, 6, 0) / 100)
        * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 15, 0) / 100)
        <b>* (1 + StampBonus(&quot;classxp&quot;) / 100)</b>
        * (1 + 5 * Dreamstuff(&quot;CloudBonus&quot;, 70) / 100)
        * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 0, 16) / 100)
        * (1 + RoyalG(&quot;StatueBon&quot;, 3, 0) / 100)
… 7 unchanged lines
        )
    t = cache.DNSM
    t.ExpGainLUK6 = 2
        * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;springEvent1&quot;) <b>+ 2</b>
        <b>* RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;xmasEvent5&quot;)</b>) + (Companions(3 = Crystal Custard) + Companions(50 = Santa Snake) + (save.OptionsListAccount[179] * Dreamstuff(&quot;AllShimmerBonuses&quot;, 0) + (GoldFoodBonuses(&quot;ClassEXPz&quot;) + (Summoning(&quot;OwlBonuses&quot;, 0, 0) + (Summoning(&quot;VotingBonusz&quot;, 15, 0) + (Holes(&quot;MonumentROGbonuses&quot;, 1, 6) + (cache.DNSM.ExpGainLUK4 + (GetSetBonus(&quot;IRON_SET&quot;, &quot;Bonus&quot;, 0, 0) + (FarmingStuffs(&quot;ExoticBonusQTY&quot;, 50, 0) + (save.OptionsListAccount[421] + (<s>StampBonus(&quot;classxp&quot;) + (</s>Thingies(&quot;FriendBonusStatz&quot;, 1, 0) + (Companions(47 = Baby Boa) + (Companions(111 = Clammie) + (Minehead(&quot;Button_Bonuses&quot;, 8, 0) + Companions(128 = Baby Troll)))))))))))))))<s>)</s>
    return WorkbenchStuff(&quot;AdditionExtraEXPnDR&quot;, 0, 0)
        * (1 + cache.DNSM.ExpGainLUK3 / 100)
        * cache.DNSM.ExpGainLUK5
… 90 unchanged lines
</pre>

</details>
