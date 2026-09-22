# ExpMulti

1.21 → 1.22. *1 changed.*

### `ExpMulti`

- **Added** JellyOperation("RoG_BonusQTY", 30, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 30, 0) / 100)`
- **Added** JellyOperation("RoG_BonusQTY", 62, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 62, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 80 unchanged lines
            * (1 + 0.4 * Companions(168 = Crystal Glunko))
            * (1 + Companions(34 = Bunny))
            * (1 + Companions(145 = Eggroll))
            <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 30, 0) / 100)</b>
            <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 62, 0) / 100)</b>
            * (
                1
                + min(0.5, Companions(128 = Baby Troll))
… 145 unchanged lines
</pre>

</details>
