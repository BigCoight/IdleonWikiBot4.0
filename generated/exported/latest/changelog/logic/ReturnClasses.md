# ReturnClasses

1.22 → 1.23. *1 changed.*

### `ReturnClasses`

- **Removed** `push_value = cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))`
- **Retuned** `push_value  ->  cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12)), in 4 places`

<details><summary>the whole rule</summary>

<pre>
… 4 unchanged lines
    for index in range(e):
        cache.DNSM.AllClassDList.push(index + 1)
else:
    <s>push_value = cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))</s>
    cache.DNSM.AllClassDN = e - 6 - 12 * floor((e - 6) / 12)
    if cache.DNSM.AllClassDN &gt; 7:
        <i>cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))</i>
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil(cache.DNSM.AllClassDN / 12)
… 7 unchanged lines
            + (cache.DNSM.AllClassDN - 4) + 6
        )
    elif cache.DNSM.AllClassDN &gt; 3:
        <i>cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))</i>
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil(cache.DNSM.AllClassDN / 12)
        )
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil((cache.DNSM.AllClassDN - 1) / 2)
        )
    elif cache.DNSM.AllClassDN &gt; 1:
        <i>cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))</i>
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil(cache.DNSM.AllClassDN / 12)
        )
    elif cache.DNSM.AllClassDN &gt; 0:
        <i>cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))</i>
    cache.DNSM.AllClassDList.push(e)
return cache.DNSM.AllClassDList
</pre>

</details>
