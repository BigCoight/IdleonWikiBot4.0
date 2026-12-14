# Ninja

1.25 → 1.26. *1 changed.*

### `Stealth`

- **Added** OreMunch("UpgBonus", 2, 2), as a percentage bonus; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`* (1 + OreMunch("UpgBonus", 2, 2) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 73 unchanged lines
        * cache.DNSM.NjaDN3 / 100
    )
    * (1 + Thingies(&quot;EmperorBon&quot;, 0, 0) / 100)
    <b>* (1 + OreMunch(&quot;UpgBonus&quot;, 2, 2) / 100)</b>
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 32, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 16, 0) / 100)
    * (1 + Ninja(&quot;NLbonuses&quot;, 23, 0) / 100)
    * (1 + 39 * Companions(163 = Smoke Devil))
</pre>

</details>
