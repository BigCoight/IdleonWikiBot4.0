# eventStatus

1.26 → 1.27. *1 changed.*

### `eventStatus`

- **Retuned** the condition `"SpoopyYes" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1794211200000 or save.NONdummies[10] < 1794211200000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))` becomes `"Snowgoog" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1799654400000 or save.NONdummies[10] < 1799654400000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))`
  <br>`"SpoopyYes" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1794211200000 or save.NONdummies[10] < 1794211200000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))  ->  "Snowgoog" == FirebaseStorage.getServerVarLoadString("EventActive") and(save.NONdummies[10] < 1799654400000 or save.NONdummies[10] < 1799654400000 + 86400000 * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass")))`

<details><summary>the whole rule</summary>

<pre>
return if <i>&quot;Snowgoog&quot;</i> == FirebaseStorage.getServerVarLoadString(&quot;EventActive&quot;)
    and (
        save.NONdummies[10] &lt; <i>1799654400000</i>
        or save.NONdummies[10] &lt; <i>1799654400000</i> + 86400000
        * max(0, FirebaseStorage.getServerVarLoad(&quot;EventTimerBypass&quot;))
    ) then &quot;On&quot; else &quot;NahOff&quot;
</pre>

</details>
