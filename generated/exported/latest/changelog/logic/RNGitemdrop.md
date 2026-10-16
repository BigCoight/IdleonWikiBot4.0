# RNGitemdrop

1.22 → 1.23. *8 changed.*

### `AllOrange`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
if save.DungUpg[0][45] != -1:
    cache.DNSM.RNGdropSourceDN1 = 45
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
if save.DungUpg[0][46] != -1:
    cache.DNSM.RNGdropSourceDN1 = 46
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
if save.DungUpg[0][47] != -1:
    cache.DNSM.RNGdropSourceDN1 = 47
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `EnhancerSoldRNG`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, 4)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, 4)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `NPCshop`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
e = 0
while e &lt; round(2 + randomFloatBetween(0.335, 0.6) * DungeonCalc(&quot;TraitBonus&quot;, 19)):
    e += 1
    n = cache.DNSM
    i = DungeonCalc(&quot;RNGdropID&quot;, 4)
    n.RNGdropSourceDN1 = i
    while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
        i = cache.DNSM
        i.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, 4)
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `Purple4`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
e = 0
while e &lt; 4:
    e += 1
    n = cache.DNSM
    i = DungeonCalc(&quot;RNGdropID&quot;, -4)
    n.RNGdropSourceDN1 = i
    t = 0
    while t &lt; 10
        and (t++, cache.DNSM.RNGdropSourceDN1 in save.DummyList2):
        i = cache.DNSM
        i.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, -4)
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `RandomBlue`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, -3)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, -3)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `RandomGreen`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, -2)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, -2)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `RandomGrey`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, 0)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, 0)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>

### `SingleCut`

- **Retuned** `Engine.engine.gameAttributes.DummyList2  ->  save.DummyList2`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyList2</i> = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc(&quot;RNGdropID&quot;, -1)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
</pre>

</details>
