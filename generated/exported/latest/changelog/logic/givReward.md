# givReward

1.22 → 1.23. *1 changed.*

### `arcade`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>return if &quot;Blank&quot; in save.InventoryOrder</i>
    <i>then if e in save.InventoryOrder</i>
    <i>then (save.ItemQuantity[save.InventoryOrder.indexOf(e)]</i> = <b>round(save.ItemQuantity[save.InventoryOrder.indexOf(e)] + t))</b>
    <b>else (</b>
        <b>save.ItemQuantity[save.InventoryOrder.indexOf(&quot;Blank&quot;)] = t,</b>
        <b>save.ItemMap[save.InventoryOrder.indexOf(&quot;Blank&quot;)] = new StringMap(),</b>
        <b>save.InventoryOrder[save.InventoryOrder.indexOf(&quot;Blank&quot;)] = e</b>
    <b>)</b>
    <b>else (</b>
        i = save.ArcUnclaim,
        if e in i
        then <b>(</b>
            i = save.ArcUnclaim,
            t = round(save.ArcUnclaim[e] + t), i[e] = t
        <b>)</b>
        else <b>(</b>save.ArcUnclaim[e] = t<s>return if &quot;Blank&quot; in save.InventoryOrder then if e in save.InventoryOrder then save.ItemQuantity[save.InventoryOrder.indexOf(e</s>)
    <s>] = e else ArcUnclaim_value</s>
<s>round(save.ItemQuantity[save.InventoryOrder.indexOf(e</s>)<s>] + t) else save.ItemQuantity[save.InventoryOrder.indexOf(&quot;Blank&quot;)] = e else ArcUnclaim_value</s>
<s>t, save.ItemMap[save.InventoryOrder.indexOf(&quot;Blank&quot;)] = e else ArcUnclaim_value</s>
<s>new StringMap(), save.InventoryOrder[save.InventoryOrder.indexOf(&quot;Blank&quot;)] = e else ArcUnclaim_value</s>
</pre>

</details>
