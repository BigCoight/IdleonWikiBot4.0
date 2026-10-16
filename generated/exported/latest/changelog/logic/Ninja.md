# Ninja

1.22 → 1.23. *5 changed.*

### `AvailableEmporiumPurchases`

- **Retuned** a constant, 47 becomes 48
  <br>`47  ->  48`

<details><summary>the whole rule</summary>

<pre>
return <i>48</i>
</pre>

</details>

### `EmporiumCost`

- **Added** `* pow(300, max(0, t - 44))`

<details><summary>the whole rule</summary>

<pre>
return (300 + 500 * t + pow(t, 3)) * pow(2.52, t) * pow(3.07, max(0, t - 28)) * pow(160, max(0, t - 38)) <b>* pow(300, max(0, t - 44))</b>
</pre>

</details>

### `GenerateItem`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 7 unchanged lines
            len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2
        )
        while i &lt; o:
            if (temp = i++<b>)</b> == round(len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2 - 1)
                or randomFloat() &lt; CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])][round(1 + 2 * temp)]<i>:</i>
                s = cache.DNSM
                <i>s.NjaDT</i> = CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]<s>, s.NjaDT = r</s>[round(2 * temp)]
                <i>if</i> Ninja(&quot;PlayerUntied&quot;, 1, 0) != 0<s>)</s>:
                    if &quot;NjItem&quot; not in str(cache.DNSM.NjaDT):
                        break
                    if not (randomFloat() &lt; 0.8
… 17 unchanged lines
                and randomFloat() &lt; 0.1 * max(0, 2.5 - save.OptionsListAccount[402] / 30):
                if randomFloat() &lt; 0.1 * (1 + Ninja(&quot;NLbonuses&quot;, 20, 0) / 150):
                    if randomFloat() &lt; 0.1 * (1 + Ninja(&quot;NLbonuses&quot;, 20, 0) / 200):
                        <b>if randomFloat() &lt; 0.1 * (1 + Ninja(&quot;NLbonuses&quot;, 20, 0) / 200)</b>
                            <b>and Ninja(&quot;NLbonuses&quot;, 29, 0) &gt; 0:</b>
                            <b>save.Ninja[60 + e][0] = &quot;NjSym3&quot;</b>
                        <b>else:</b>
                            save.Ninja[60 + e][0] = &quot;NjSym2&quot;
                    else:
                        save.Ninja[60 + e][0] = &quot;NjSym1&quot;
… 28 unchanged lines
                            save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2) * Ninja(&quot;NLbonuses&quot;, 10, 0)), Ninja(&quot;NLbonuses&quot;, 10, 0))
        if cache.DNSM.NjaDT not in save.Ninja[106]:
            save.Ninja[106].push(cache.DNSM.NjaDT)
        if save.Ninja[102][5] == 1<i>:</i>
            if cache.DNSM.NjaDN22 == -1
                and cache.DNSM.NjaDN2 &lt; 0.8 + save.Lv0[17] / (300 + save.Lv0[17]) * 0.18<i>:</i>
                t = CustomMaps.NjEQ
                <i>if t[</i>str(cache.DNSM.NjaDT)<s>, if t[s</s>][0] != 0<i>:</i>
                    t = CustomMaps.NjEQ
                    <i>if t[</i>str(cache.DNSM.NjaDT)<s>, if t[s</s>][0] != 4<i>:</i>
                        t = CustomMaps.NjEQ
                        <i>i</i> = <b>t[</b>str(cache.DNSM.NjaDT)<s>, i = t[s</s>][0] != 5
                    <s>)</s>else<b>:</b>
                        i = false
                <s>)</s>else<b>:</b>
                    i = false
            <s>)</s>else<b>:</b>
                i = false
            <i>if</i> i<i>:</i>
                save.Ninja[60 + e][0] = &quot;Blank&quot;
                <s>,</s>save.Ninja[60 + e][1] = 0
            <i>if</i> save.OptionsListAccount[535] == 1<s>)</s>:
                cache.DNSM.NjaDNsuperTrash = 0
                t = CustomMaps.NjEQ
                s = str(cache.DNSM.NjaDT)
… 31 unchanged lines
</pre>

</details>

### `JadeUpgCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
Ninja_value = 1
    / (1 + Ninja(&quot;NinjaBonus&quot;, 11, -1) / 100)
    / (
        (1 + Ninja(&quot;NLbonuses&quot;, 1, 0) / 100)
        * (1 + Ninja(&quot;GemstoneBonus&quot;, 6, 0) / 100)
        * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
    )
Ninja_entry = save.Ninja[103][floor(t)]
NinjaUpg_entry2 = CustomLists.NinjaUpg[floor(t)][8]
NinjaUpg_entry = CustomLists.NinjaUpg[floor(t)][7]
cache.DNSM.NjaDN3 = 1 / pow(1 + Ninja(&quot;NLbonuses&quot;, 0, 0) / 100, floor(Ninja_entry / 100))
if t &gt; 16:
    return <b>if t == 31 then pow(10, 55) * Ninja_value * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry)</b>
        <b>* cache.DNSM.NjaDN3 else</b> pow(10, floor(2 * (t - 15))) * Ninja_value * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry)
        * cache.DNSM.NjaDN3
elif t == 8:
    return Ninja_value
        * (1 / (1 + cache.DNSM.AlchBubbles.Y10 / 100)) * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry)
        * cache.DNSM.NjaDN3
elif t == 0:
    return pow(10, 45) * Ninja_value * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry) * cache.DNSM.NjaDN3
elif t == 13:
    return Ninja_value * NinjaUpg_entry
        * pow(1 + (NinjaUpg_entry2 - 1) / (1 + Ninja(&quot;NLbonuses&quot;, 18, 0) / 1500), Ninja_entry)
        * cache.DNSM.NjaDN3
elif t == 1:
    return Ninja_value * NinjaUpg_entry
        * pow(1 + (NinjaUpg_entry2 - 1) / (1 + Ninja(&quot;NLbonuses&quot;, 26, 0) / 1500), Ninja_entry)
        * cache.DNSM.NjaDN3
elif t == 3:
    return Ninja_value
        * (1 / (1 + Ninja(&quot;NLbonuses&quot;, 24, 0) / 100)) * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry)
        * cache.DNSM.NjaDN3
elif t == 4:
    return Ninja_value
        * (1 / (1 + Ninja(&quot;NLbonuses&quot;, 25, 0) / 100)) * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry)
        * cache.DNSM.NjaDN3
else:
    return Ninja_value * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry) * cache.DNSM.NjaDN3
</pre>

</details>

### `NLbonuses`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>Ninja_entry</i> = save.Ninja[103][floor(t)]
<i>NinjaUpg_entry =</i> CustomLists.NinjaUpg[floor(t)][5]
if t == 99:
    return 1
elif t == 11:
    return round(
        <i>(Ninja_entry + save.Menagerie[7][floor(t)]) * NinjaUpg_entry</i>
        + save.Ninja[103][3] * save.OptionsListAccount[231]
        + Ninja(&quot;NinjaBonus&quot;, 21, -1)
        + ceil(Ninja(&quot;GemstoneBonus&quot;, 7, 0))
        + floor(
            GamingStatType(&quot;PaletteBonus&quot;, 30, 0)
            + Summoning(&quot;VaultUpgBonus&quot;, 88, 0)
            + 100 * Dreamstuff(&quot;CloudBonus&quot;, 53)
        )
    )
elif t in (6, 7, 10, 12):
    return <i>(Ninja_entry</i> + <b>save.Menagerie[7][floor(t)])</b>
        <b>* NinjaUpg_entry + (</b>
            save.Ninja[103][3]
            <b>+ save.Menagerie[7][floor(t)]</b>
        <b>)</b>
        * save.OptionsListAccount[231]
<b>elif t &lt; 17:</b>
    <b>return (Ninja_entry + save.Menagerie[7][floor(t)]) * NinjaUpg_entry</b>
else:
    return <i>Ninja_entry * NinjaUpg_entry</i>
</pre>

</details>
