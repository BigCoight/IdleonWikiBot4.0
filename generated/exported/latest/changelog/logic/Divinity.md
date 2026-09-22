# Divinity

1.21 → 1.22. *1 changed.*

### `BlessingMaxLV`

- **Added** JellyOperation("RoG_BonusQTY", 49, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 49, 0)`
- **Added** JellyOperation("RoG_BonusQTY", 63, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 63, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    100
    + Thingies(&quot;CoralKidUpgBonus&quot;, 1, 0)
    + Minehead(&quot;BonusQTY&quot;, 9, 0)
    + Summoning(&quot;VaultUpgBonus&quot;, 76, 0)
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 49, 0)</b>
    <b>+ JellyOperation(&quot;RoG_BonusQTY&quot;, 63, 0)</b>
)
</pre>

</details>
