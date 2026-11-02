# DamageDealed

1.24 → 1.25. *1 changed.*

### `Max`

- **Added** Labb("TotalGreenSigils", "0", 0, 0) and ResearchStuff("Grid_Bonus", 127, 0), as a percentage bonus, capped at 100
  <br>`* (1 + min(100, Labb("TotalGreenSigils", "0", 0, 0) * ResearchStuff("Grid_Bonus", 127, 0)) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 343 unchanged lines
    cache.DNSM.DamageDealtLIST[2] *= max(1, (1 + Companions(12 = Ancient Golem)) * (1 + Companions(33 = Chippy)) * (1 + 2 * Companions(160 = Glunko The Massive)) * (1 + 0.5 * Companions(168 = Crystal Glunko)) * (1 + Companions(170 = Magician Grub)))
        * (1 + min(1.5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Crystal6&quot;), 15) / 100)
        * (1 + Summoning2(&quot;MeritocBonusz&quot;, 5, 0) / 100)
        <b>* (</b>
            <b>1</b>
            <b>+ min(</b>
                <b>100,</b>
                <b>Labb(&quot;TotalGreenSigils&quot;, &quot;0&quot;, 0, 0)</b>
                <b>* ResearchStuff(&quot;Grid_Bonus&quot;, 127, 0)</b>
            <b>) / 100</b>
        <b>)</b>
    if save.BundlesReceived.bon_a == 1:
        cache.DNSM.DamageDealtLIST[2] = 1.5 * cache.DNSM.DamageDealtLIST[2]
    cache.DNSM.DamageDealtLIST[2] *= (1 + cache.DNSM.FamBonusQTYs[80] / 100)
… 9 unchanged lines
</pre>

</details>
