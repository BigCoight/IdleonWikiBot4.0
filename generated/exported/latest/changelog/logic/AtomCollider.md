# AtomCollider

1.21 → 1.22. *1 changed.*

### `AtomsAvailableAtAll`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return round(
    11
    + min(1, Windwalker(&quot;CompassBonus&quot;, 47, 0))
    + min(1, Windwalker(&quot;CompassBonus&quot;, 58, 0))
    <b>+ min(1, JellyOperation(&quot;RoG_BonusQTY&quot;, 17, 0))</b>
    + min(1, Minehead(&quot;BonusQTY&quot;, 7, 0))
    + min(1, SushiStuff(&quot;RoG_BonusQTY&quot;, 22, 0))
)
</pre>

</details>
