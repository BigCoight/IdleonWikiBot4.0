# ResearchStuff

1.21 → 1.22. *5 changed.*

### `Grid_PTSearned`

*the change could not be isolated to a term, so the rule is shown whole.*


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
        <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 4, 0)</b>
        <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 57, 0)</b>
    )
    + floor(save.Lv0[20] / 10) * round(1 + (min(1, floor(save.Lv0[20] / 60)) + ResearchStuff(&quot;Grid_Bonus&quot;, 50, 1)))
)
</pre>

</details>

### `Kalei_MultiBase`

- **Added** JellyOperation("RoG_BonusQTY", 25, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 25, 0)`

<details><summary>the whole rule</summary>

<pre>
return (
    30
    + ResearchStuff(&quot;Grid_Bonus&quot;, 52, 0)
    + ResearchStuff(&quot;Grid_Bonus&quot;, 72, 0)
    + 6 * Ninja(&quot;EmporiumBonus&quot;, 46, 0)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 25, 0)</b>
) / 100
</pre>

</details>

### `MaxRoll`

- **Added** JellyOperation("RoG_BonusQTY", 12, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 12, 0)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    100
    + ResearchStuff(&quot;Grid_Bonus&quot;, 51, 1)
    + SushiStuff(&quot;RoG_BonusQTY&quot;, 30, 0)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 12, 0)</b>
)
</pre>

</details>

### `ObservationInsightExpRate`

- **Added** JellyOperation("RoG_BonusQTY", 7, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 7, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.ResearchInsightDN = 0
for index in range(round(len(save.Research[5]) / 4)):
    if save.Research[5][round(4 * index + 3)] == 1
        and save.Research[5][round(4 * index + 2)] == t:
        cache.DNSM.ResearchInsightDN += 1
cache.DNSM.ResearchInsightDN = 3
    * cache.DNSM.ResearchInsightDN
    * (
        1
        + (
            ResearchStuff(&quot;Grid_Bonus&quot;, 92, 0)
            + ResearchStuff(&quot;Grid_Bonus&quot;, 91, 0)
        ) / 100
    )
    * (1 + 35 * Ninja(&quot;EmporiumBonus&quot;, 46, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 7, 0) / 100)</b>
    * ResearchStuff(&quot;Kalei_MultiTot&quot;, t, 0)
return cache.DNSM.ResearchInsightDN
</pre>

</details>

### `ResearchEXPmulti`

- **Added** JellyOperation("RoG_BonusQTY", 0, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 0, 0) / 100)`
- **Added** JellyOperation("RoG_BonusQTY", 23, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 23, 0) / 100)`
- **Added** JellyOperation("RoG_BonusQTY", 46, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 46, 0) / 100)`
- **Added** JellyOperation("RoG_BonusQTY", 54, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 54, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 41 unchanged lines
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 0, 0) / 100)
    * (1 + Holes2(&quot;Cglunko_upgBon&quot;, 11, 0) / 100)
    * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 2, 16) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 0, 0) / 100)</b>
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 23, 0) / 100)</b>
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 46, 0) / 100)</b>
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 54, 0) / 100)</b>
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 1, 0))
</pre>

</details>
