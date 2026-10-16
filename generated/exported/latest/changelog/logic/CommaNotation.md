# CommaNotation

1.22 → 1.23. *1 changed.*

### `CommaNotation`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.CommaDT1 = &quot;&quot;
cache.DNSM.CommaDT2 = str(round(e))
cache.DNSM.CommaDT3 = &quot;&quot;
if e &gt; 1000000000:
    cache.DNSM.CommaDT2 = str(round(e / 1000000))
    cache.DNSM.CommaDT3 = &quot;M&quot;
    if e &gt; 1000000000000000:
        cache.DNSM.CommaDT2 = str(round(e / 1000000000000))
        cache.DNSM.CommaDT3 = &quot;T&quot;
        if e &gt; 1000000000000000000000:
            cache.DNSM.CommaDT2 = str(round(e / 1000000000000000000))
            cache.DNSM.CommaDT3 = &quot;QQ&quot;
cache.DNSM.CommaDN1 = floor((len(str(cache.DNSM.CommaDT2)) - 1) / 3) + 1
i = len(str(cache.DNSM.CommaDT2)) - 3
    * floor((len(str(cache.DNSM.CommaDT2)) - 1) / 3)
cache.DNSM.CommaDN2 = i
e = 0
while e &lt; floor(cache.DNSM.CommaDN1):
    <s>if</s>i = e
    <b>e</b> +<i>= 1</i>
    <i>if i</i> == 0:
        cache.DNSM.CommaDT1 = str(cache.DNSM.CommaDT2).substring(0, floor(cache.DNSM.CommaDN2))
    else:
        cache.DNSM.CommaDT1 += &quot;,&quot; + str(cache.DNSM.CommaDT2).substring(floor(cache.DNSM.CommaDN2 + 3 * (i - 1)), floor(cache.DNSM.CommaDN2 + 3 * i))
if &quot;&quot; != cache.DNSM.CommaDT3:
    cache.DNSM.CommaDT1 += str(cache.DNSM.CommaDT3)
return cache.DNSM.CommaDT1
</pre>

</details>
