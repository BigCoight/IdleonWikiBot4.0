# TotalStats

1.25 → 1.26. *1 changed.*

### `Drop_Rarity`

- **Added** Stuff2("CelestialSkullBonus", 1, 0), multiplicative, in the branch for `Dungon() == -1`, `t[e]`; `Stuff2.CelestialSkullBonus` is new in this patch: `if t == 0: return max(1, 1 + 5 * save.OptionsListAccount[670] / 100) elif t == 1: return max(1, 1 + (save.OptionsListAccount[670] - 19) / 100) elif t == 2: return max(1, 1 + 3 * (save.OptionsListAccount[670] - 39) / 100) else: return 1`
  <br>`* Stuff2("CelestialSkullBonus", 1, 0)`

<details><summary>the whole rule</summary>

<pre>
… 65 unchanged lines
        * (1 + ArcaneType(&quot;ArcaneMapMulti_bon&quot;, 0, 0) / 100)
        * (1 + RoyalG(&quot;StatueBon&quot;, 1, 0) / 100)
        * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 24, 0) / 100)
        <b>* Stuff2(&quot;CelestialSkullBonus&quot;, 1, 0)</b>
        * (1 + CardBonus(101 = +{% Drop Rate Multi) / 100)
        * (1 + cache.DNSM.FamBonusQTYs[32] / 100)
        * (1 + 0.3 * Companions(168 = Crystal Glunko))
… 37 unchanged lines
</pre>

</details>
