# Divinity

1.22 → 1.23. *3 changed.*

### `DivPTSPerHr`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
Divinity_entry = save.Divinity[floor(t)]
<s>return (</s>cache.DNSM.DivPerHr = 0
<s>,</s>if Divinity_entry == 0<i>:</i>
    cache.DNSM.DivPerHr = 1
<i>elif</i> Divinity_entry == 1<i>:</i>
    cache.DNSM.DivPerHr = 2
<i>elif</i> Divinity_entry == 2<i>:</i>
    cache.DNSM.DivPerHr = 4
<i>elif</i> Divinity_entry == 3<i>:</i>
    cache.DNSM.DivPerHr = 0
<i>elif</i> Divinity_entry == 4<i>:</i>
    cache.DNSM.DivPerHr = 2
<i>elif</i> Divinity_entry == 5<i>:</i>
    cache.DNSM.DivPerHr = 0
<i>elif</i> Divinity_entry == 6<i>:</i>
    cache.DNSM.DivPerHr = 8
<i>elif</i> Divinity_entry == 7<i>:</i>
    cache.DNSM.DivPerHr = 15
<i>return</i> if i == 999 then cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + 0.25 * CompLV2(0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 46, 0) / 100)
    <b>* (1 + Thingies(&quot;CoralKidUpgBonus&quot;, 6, 0) / 100)</b>
    * Divinity(&quot;DivMultiTOTAL&quot;, 0, 0)
    * (1 + getbonus2(1, 505, -1) / 100)
    * max(1, 1 + Divinity(&quot;Bonus_MAJOR&quot;, 0, 6))
… 26 unchanged lines
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + 0.25 * CompLV2(0))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 46, 0) / 100)
    <b>* (1 + Thingies(&quot;CoralKidUpgBonus&quot;, 6, 0) / 100)</b>
    * (1 + getbonus2(1, 505, -1) / 100)
    * Divinity(&quot;DivPerHr&quot;, t, 0)
    * Divinity(&quot;DivMultiTOTAL&quot;, 0, 0)
… 23 unchanged lines
            + Summoning(&quot;VaultUpgBonus&quot;, 71, 0)
        ) / 100
    )
<s>)</s>
</pre>

</details>

### `DivPerHr_EXP`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
Divinity_entry = save.Divinity[floor(t)]
<s>return (</s>cache.DNSM.DivPerHr = 0
<s>,</s>if Divinity_entry == 0<i>:</i>
    cache.DNSM.DivPerHr = 1
<i>elif</i> Divinity_entry == 1<i>:</i>
    cache.DNSM.DivPerHr = 2
<i>elif</i> Divinity_entry == 2
    or Divinity_entry == 3<i>:</i>
    cache.DNSM.DivPerHr = 1
<i>elif</i> Divinity_entry == 4<i>:</i>
    cache.DNSM.DivPerHr = 7
<i>elif</i> Divinity_entry == 5<i>:</i>
    cache.DNSM.DivPerHr = 3
<i>elif</i> Divinity_entry == 6<i>:</i>
    cache.DNSM.DivPerHr = 8
<i>elif</i> Divinity_entry == 7<i>:</i>
    cache.DNSM.DivPerHr = 10
<i>return</i> cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 15, 0) / 100)
    * SkillStats(&quot;AllSkillxpMULTI&quot;)
    * (1 + Thingies(&quot;CoralKidUpgBonus&quot;, 0, 0) / 100)
    <b>* (1 + Thingies(&quot;CoralKidUpgBonus&quot;, 8, 0) / 100)</b>
    * max(1, 1 + Divinity(&quot;Bonus_MAJOR&quot;, 0, 6))
    * (1 + getbonus2(1, 506, -1) / 100)
    * (1 + Companions(16 = Crystal Capybara))
… 21 unchanged lines
            + Summoning(&quot;VaultUpgBonus&quot;, 72, 0)
        ) / 100
    )
<s>)</s>
</pre>

</details>

### `OfferingCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.DivOffzCost</i> = (
    20
    * pow(save.Divinity[25] + 1.3, 2.3)
    * pow(2.2, save.Divinity[25]) + 60
)
    * Divinity(&quot;OfferingOdds&quot;, t, 0)
<i>if</i> save.Divinity[25] &gt; 2<i>:</i>
    cache.DNSM.DivOffzCost *<b>=</b> pow(
        min(1.8, max(1, 1 + FirebaseStorage.getServerVarLoad(&quot;DivCostAfter3&quot;) / 100)),
        save.Divinity[25] - 2
    )
<i>return</i> if cache.DNSM.DivOffzCost &lt; 1 then 1
    else if cache.DNSM.DivOffzCost &lt; 1000000
    then ceil(cache.DNSM.DivOffzCost)
    else cache.DNSM.DivOffzCost
<s>)</s>
</pre>

</details>
