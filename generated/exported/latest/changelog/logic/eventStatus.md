# eventStatus

1.23b → 1.24. *1 changed.*

### `eventStatus`

- **Retuned** the condition `"CropFun" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1789974000000 or save.NONdummies[10] < 1789974000000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))` becomes `"SpoopyYes" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1794211200000 or save.NONdummies[10] < 1794211200000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))`
  <br>`"CropFun" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1789974000000 or save.NONdummies[10] < 1789974000000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))  ->  "SpoopyYes" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1794211200000 or save.NONdummies[10] < 1794211200000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))`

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
