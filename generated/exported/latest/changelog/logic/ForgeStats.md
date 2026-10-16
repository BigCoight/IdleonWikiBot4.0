# ForgeStats

1.22 → 1.23. *1 changed.*

### `ForgeStats`

- **Added** MenagerieStuff("BoostQTY", 11, 0), as a percentage bonus
  <br>`* (1 + MenagerieStuff("BoostQTY", 11, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 63 unchanged lines
            ) / 100
        )
elif e == 2:
    return <b>(</b>
        5 * save.FurnaceLevels[2]
        + 30 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Godshard&quot;) + 100
    <b>)</b>
        <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 11, 0) / 100)</b>
elif e == 3:
    return save.FurnaceLevels[3]
elif e == 4:
… 5 unchanged lines
</pre>

</details>
