# Sailing

1.21 → 1.22. *1 changed.*

### `BoatArtiMulti`

- **Added** JellyOperation("RoG_BonusQTY", 19, 0), as a percentage bonus
  <br>`* (1 + JellyOperation("RoG_BonusQTY", 19, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 32 unchanged lines
    * max(1, pow(1.5, Stuff2(&quot;PurpleChestSlugsOwned&quot;, 0, 0)))
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 7, 0) / 100)
    * (1 + Summoning(&quot;WinBonus&quot;, 3, 0) / 100)
    <b>* (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 19, 0) / 100)</b>
    * Sailing(&quot;DaveyJonesBonus&quot;, t, 0)
    * (1 + MainframeBonus(14) / 100)
    * (1 + Thingies(&quot;LoreEpiBon&quot;, 3, 0) / 100)
… 12 unchanged lines
</pre>

</details>
