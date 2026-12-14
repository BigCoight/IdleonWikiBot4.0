# ExpMulti

1.25 → 1.26. *1 changed.*

### `ExpMulti`

- **Added** Stuff2("CelestialSkullBonus", 0, 0), multiplicative, in the branch for `e == 0`, `t.ExpGainLUK5`; `Stuff2.CelestialSkullBonus` is new in this patch: `if t == 0: return max(1, 1 + 5 * save.OptionsListAccount[670] / 100) elif t == 1: return max(1, 1 + (save.OptionsListAccount[670] - 19) / 100) elif t == 2: return max(1, 1 + 3 * (save.OptionsListAccount[670] - 39) / 100) else: return 1`
  <br>`* Stuff2("CelestialSkullBonus", 0, 0)`

<details><summary>the whole rule</summary>

<pre>
… 79 unchanged lines
            * (1 + Companions(32 = Whale))
            * (1 + 0.2 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 15 = 1.20X CLASS EXP, 0))
            * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 23, 0) / 100)
            <b>* Stuff2(&quot;CelestialSkullBonus&quot;, 0, 0)</b>
            * (1 + 0.4 * Companions(168 = Crystal Glunko))
            * (1 + Companions(34 = Bunny))
            * (1 + Companions(145 = Eggroll))
… 149 unchanged lines
</pre>

</details>
