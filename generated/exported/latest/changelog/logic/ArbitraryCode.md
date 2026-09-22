# ArbitraryCode

1.21 → 1.22. *1 changed.*

### `CrystalSpawn`

- **Retuned** `CardBonus(14 = +{% Crystal Mob Spawn Chance)  ->  JellyOperation("RoG_BonusQTY", 8, 0)`
- **Added** CardBonus 14 (+{% Crystal Mob Spawn Chance), as a percentage bonus
  <br>`* (1 + CardBonus(14 = +{% Crystal Mob Spawn Chance) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    5
    * Summoning(&quot;EventShopOwned&quot;, 42, 0)
    + (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100)
    * (
        1
        + (
            cache.DNSM.BoxRewards.CrystalSpawn
            + Shrine(6 = Crescent Shrine)
            + Companions(171 = Armadillo)
            + <i>JellyOperation</i>(<i>&quot;RoG_BonusQTY&quot;, 8, 0</i>)
        ) / 100
    )
    * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100)
    * (1 + StampBonus(&quot;CrySpawn&quot;) / 100)
    <b>* (1 + CardBonus(14 = +{% Crystal Mob Spawn Chance) / 100)</b>
) / 2000
</pre>

</details>
