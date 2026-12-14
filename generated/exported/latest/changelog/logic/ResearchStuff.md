# ResearchStuff

1.25 → 1.26. *1 changed.*

### `ResearchEXPmulti`

- **Added** OreMunch("UpgBonus", 1, 3), additive; `OreMunch.UpgBonus` is new in this patch: `return CustomLists.OreMunch[floor(t)][floor(i)][3] * save.Research[20][round(5 * t + i)]`
  <br>`+ OreMunch("UpgBonus", 1, 3)`
- **Added** Stuff2("CelestialSkullBonus", 2, 0), multiplicative; `Stuff2.CelestialSkullBonus` is new in this patch: `if t == 0: return max(1, 1 + 5 * save.OptionsListAccount[670] / 100) elif t == 1: return max(1, 1 + (save.OptionsListAccount[670] - 19) / 100) elif t == 2: return max(1, 1 + 3 * (save.OptionsListAccount[670] - 39) / 100) else: return 1`
  <br>`* Stuff2("CelestialSkullBonus", 2, 0)`

<details><summary>the whole rule</summary>

<pre>
… 25 unchanged lines
        + 35 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 8 = 1.50X TOTAL SPELUNKING POW, 0)
        + 10 * RiftStuff(&quot;RiftSkillBonus,19&quot;, 0)
        + 15 * RiftStuff(&quot;RiftSkillBonus,19&quot;, 3)
        <b>+ OreMunch(&quot;UpgBonus&quot;, 1, 3)</b>
    ) / 100
)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 70, 0) / 100)
… 4 unchanged lines
    * (1 + 3 * save.Dream[14] / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 0, 0) / 100)
    * (1 + ArcadeBonus(63 = }x Research XP) / 100)
    <b>* Stuff2(&quot;CelestialSkullBonus&quot;, 2, 0)</b>
    * max(1, RandomEvent(&quot;KillroyBonuses&quot;, 5, 0))
    * max(
        1,
… 17 unchanged lines
</pre>

</details>
