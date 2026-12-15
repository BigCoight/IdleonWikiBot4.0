# ForgeStats

1.25 → 1.26. *1 changed.*

### `ForgeStats`

- **Added** Stuff2("ResFund_BonTOT", 0, 5), additive, in 2 places
  <br>`+ Stuff2("ResFund_BonTOT", 0, 5)`
- **Added** `+ 100`
- **Retuned** `100  ->  Stuff2("ResFund_BonTOT", 0, 4)`

<details><summary>the whole rule</summary>

<pre>
… 7 unchanged lines
                &quot;add&quot;, 10, 10,
                round(save.FurnaceLevels[1]), 0, 0
            )
            <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 0, 5)</b>
        )
        * (
            1
… 25 unchanged lines
                &quot;add&quot;, 10, 10,
                round(save.FurnaceLevels[1]), 0, 0
            )
            <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 0, 5)</b>
        )
        * (
            1
… 20 unchanged lines
        )
elif e == 2:
    return (
        <b>100</b>
        <b>+</b> 5 * save.FurnaceLevels[2]
        + 30 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Godshard&quot;)
        + <i>Stuff2(&quot;ResFund_BonTOT&quot;, 0, 4)</i>
    )
        * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 11, 0) / 100)
elif e == 3:
… 7 unchanged lines
</pre>

</details>
