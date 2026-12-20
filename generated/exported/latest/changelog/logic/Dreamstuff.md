# Dreamstuff

1.26 → 1.27. *1 changed.*

### `AllShimmerBonuses`

- **Retuned** a constant, 4 becomes 10
  <br>`4  ->  10`

<details><summary>the whole rule</summary>

<pre>
return max(1, min(<i>10</i>, 1 + 100 * Sailing(&quot;ArtifactBonus&quot;, 31, 0) / 100))
</pre>

</details>
