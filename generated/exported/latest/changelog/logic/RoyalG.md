# RoyalG

1.24 → 1.25. *2 changed.*

### `OutpostResourceRate`

- **Retuned** a constant, 5 becomes 6
  <br>`5  ->  6`

<details><summary>the whole rule</summary>

<pre>
… 68 unchanged lines
        * RoyalG(&quot;ArmoryUpgBonus&quot;, 53, 0) / 100
    )
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 10, 0) / 100)
    * min(5, 1 + 10 * max(0, round(save.RoyalMaps[floor(t)][0] - <i>6</i>)) / 100)
</pre>

</details>

### `OutpostUnitSlots`

- **Retuned** a constant, 6 becomes 7
  <br>`6  ->  7`

<details><summary>the whole rule</summary>

<pre>
return min(9, min(<i>7</i>, 1 + save.RoyalMaps[floor(t)][0]))
</pre>

</details>
