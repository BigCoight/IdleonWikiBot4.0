# SushiStuff

1.23b → 1.24. *1 changed.*

### `FuelCap`

- **Added** Summoning("EventShopOwned", 66, 0), as a multiplier, 9 per unit
  <br>`* (1 + 9 * Summoning("EventShopOwned", 66, 0))`

<details><summary>the whole rule</summary>

<pre>
return (200 + SushiStuff(&quot;KnowledgeBonusTOT&quot;, 3, 0))
    * (1 + min(1, save.BundlesReceived.bon_v))
    <b>* (1 + 9 * Summoning(&quot;EventShopOwned&quot;, 66, 0))</b>
    * (
        1
        + (
            SushiStuff(&quot;UpgradeQTY&quot;, 1, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 2, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 3, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 4, 0)
            + SushiStuff(&quot;UpgradeQTY&quot;, 5, 0)
        ) / 100
    )
    * (1 + save.Sushi[2][2] / 100)
    * (1 + save.Sushi[2][3] / 100)
    * (1 + save.Sushi[2][4] / 100)
    * (1 + save.Sushi[2][5] / 100)
</pre>

</details>
