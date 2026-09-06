# ResearchStuff

1.20d → 1.21. *1 changed.*

### `Grid_PTSearned`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return floor(
    save.Lv0[20]
    + 10 * Companions(153 = Rift Stalker)
    + 5 * CompLV2(153)
    + (
        SushiStuff(&quot;RoG_BonusQTY&quot;, 3, 0)
        + SushiStuff(&quot;RoG_BonusQTY&quot;, 13, 0)
        + min(10, round(save.Sailing[3][37]))
        <b>+ save.Tasks[2][6][3]</b>
    )
    + floor(save.Lv0[20] / 10) * round(1 + (min(1, floor(save.Lv0[20] / 60)) + ResearchStuff(&quot;Grid_Bonus&quot;, 50, 1)))
)
</pre>

</details>
