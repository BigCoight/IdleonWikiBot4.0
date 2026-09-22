# TotalStats

1.21 → 1.22. *1 changed.*

### `Drop_Rarity`

- **Added** JellyOperation("RoG_BonusQTY", 14, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 14, 0)`

<details><summary>the whole rule</summary>

<pre>
… 95 unchanged lines
        )
        * (
            1
            + <b>(</b>
                SushiStuff(&quot;RoG_BonusQTY&quot;, 48, 0)
                <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 14, 0)</b>
            <b>)</b> / 100
        )
        * max(1, Minehead(&quot;GlimboDRmulti&quot;, 0, 0))
        * (1 + Summoning(&quot;TomeBonus&quot;, 7, 0) / 100)
… 18 unchanged lines
</pre>

</details>
