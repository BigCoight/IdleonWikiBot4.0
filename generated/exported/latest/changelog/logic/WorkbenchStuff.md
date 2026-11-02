# WorkbenchStuff

1.24 → 1.25. *1 changed.*

### `AdditionExtraPrinting`

- **Added** save.OptionsListAccount[479] and Thingies("LegendPTS_bonus", 17, 0), as a percentage bonus
  <br>`* (1 + save.OptionsListAccount[479] * Thingies("LegendPTS_bonus", 17, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + save.OptionsListAccount[125]
    * (2 + Sailing(&quot;ArtifactBonus&quot;, 4, 1)) / 100
)
    * (
        1
        + getbonus2(1, 178, -1)
        * getLOG(save.OptionsListAccount[138]) / 100
    )
    * (
        1
        + (
            RiftStuff(&quot;RiftSkillETC&quot;, 3)
            + Ninja(&quot;PristineBon&quot;, 15, 0)
        ) / 100
    )
    * (1 + Summoning(&quot;VotingBonusz&quot;, 11, 0) / 100)
    * (
        1 + 2
        * save.OptionsListAccount[323]
        * Summoning(&quot;EventShopOwned&quot;, 4, 0) / 100
    )
    * (
        1
        + save.OptionsListAccount[354]
        * Companions(17 = Biggole Mole) / 100
    )
    * (
        1
        + save.OptionsListAccount[364]
        * Windwalker(&quot;CompassBonus&quot;, 43, 0) / 100
    )
    <b>* (</b>
        <b>1</b>
        <b>+ save.OptionsListAccount[479]</b>
        <b>* Thingies(&quot;LegendPTS_bonus&quot;, 17, 0) / 100</b>
    <b>)</b>
</pre>

</details>
