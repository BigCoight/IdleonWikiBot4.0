# killmonsterQuest

1.22 → 1.23. *2 changed.*

### `caveB`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<b>save.Holes[11][27] += t * Holes(&quot;XtraMushKillz&quot;, 0, 0)</b>
return (
    <s>save.Holes[11][27] = save.Holes[11][27]</s>
    <s>+ t * Holes(&quot;XtraMushKillz&quot;, 0, 0),</s>save.Holes[11][28] = save.Holes[11][28] + t
    * Holes(&quot;XtraMushKillz&quot;, 0, 0)
)
</pre>

</details>

### `caveC`

- **Added** `save.Holes[11][63] + = t`
- **Removed** `= save.Holes[11][63] + t`

<details><summary>the whole rule</summary>

<pre>
<b>save.Holes[11][63] += t</b>
return save.Holes[11][63]<s>= save.Holes[11][63] + t</s>
</pre>

</details>
