# RoyalG

1.22 → 1.23. *2 changed.*

### `OutpostROGbon`

- **Removed** `+ 1`
- **Added** `+ 1`

<details><summary>the whole rule</summary>

<pre>
if save.RoyalG[3][2] == t:
    RoyalG_value = <s>1 +</s>max(1, RoyalG(&quot;TotalStatz&quot;, 4, 0) - 6)
        / (40 + max(1, RoyalG(&quot;TotalStatz&quot;, 4, 0) - 6))
    if t == 0:
        return <b>1 +</b> RoyalG_value * 10
    elif t == 1:
        return <b>1 +</b> RoyalG_value * 2
    elif t == 2:
        return <b>1 +</b> RoyalG_value
    elif t == 3:
        return <b>1 +</b> RoyalG_value * 4
    else:
        return 1
else:
    return 1
</pre>

</details>

### `SF_maxLV`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
return <b>round(</b>3 <b>+ min(1, MenagerieStuff(&quot;UnlockOwned&quot;, 17, 0)))</b>
</pre>

</details>
