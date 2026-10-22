# eventStatus

1.23b → 1.24. *1 changed.*

### `eventStatus`

- **Retuned** `"CropFun"  ->  "SpoopyYes"`
- **Retuned** a constant, 1789974000000 becomes 1794211200000, in 2 places
  <br>`1789974000000  ->  1794211200000`

<details><summary>the whole rule</summary>

<pre>
return if <i>&quot;SpoopyYes&quot;</i> == FirebaseStorage.getServerVarLoadString(&quot;EventActive&quot;)
    and (
        save.NONdummies[10] &lt; <i>1794211200000</i>
        or save.NONdummies[10] &lt; <i>1794211200000</i> + 86400000
        * max(0, FirebaseStorage.getServerVarLoad(&quot;EventTimerBypass&quot;))
    ) then &quot;On&quot; else &quot;NahOff&quot;
</pre>

</details>
