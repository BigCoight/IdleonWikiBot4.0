# Ninja

1.21 → 1.22. *1 changed.*

### `Stealth`

- **Added** JellyOperation("RoG_BonusQTY", 16, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 16, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 74 unchanged lines
    )
    * (1 + Thingies(&quot;EmperorBon&quot;, 0, 0) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 32, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 16, 0) / 100)</b>
    * (1 + Ninja(&quot;NLbonuses&quot;, 23, 0) / 100)
    * (1 + 39 * Companions(163 = Smoke Devil))
</pre>

</details>
