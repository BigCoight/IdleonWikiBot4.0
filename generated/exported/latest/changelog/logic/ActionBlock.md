# ActionBlock

1.26 → 1.27. *1 changed.*

### `MakeOutpost_RG`

- **Retuned** `deleter  ->  delete_`

<details><summary>the whole rule</summary>

<pre>
if len(save.RoyalMaps[floor(s)]) &lt; 3:
    if s == 2
        and save.RoyalG[3][3] == 2:
        save.RoyalG[3][3] = 3
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(0)
    save.DummyList2.push(211111111)
    save.DummyList2.push(0)
    save.RoyalMaps[floor(s)] = save.DummyList2
    save.DummyList2 = []
    y = cache.DNSM
    if cache.DNSM.TotKngdSt is set:
        y = cache.DNSM.TotKngdSt
        if cache.DNSM.TotKngdSt[&quot;4&quot;] is set:
            if cache.DNSM.TotKngdSt[&quot;4&quot;] is set:
                <i>delete_</i>[&quot;4&quot;]
</pre>

</details>
