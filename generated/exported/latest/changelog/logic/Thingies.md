# Thingies

1.22 → 1.23. *6 added, 10 changed.*

**New rules (6):** `Have_ban_k`, `Have_ban_l`, `Have_ban_m`, `Have_bon_x`, `Have_bon_y`, `TotalMSAwaves`

### `AccountLV`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.StuffioDN = 0
e = save.PlayerDATABASE
<s>s = len(</s>i = keys(e)
<b>s = len(i</b>)
t = 0
while t &lt; s:
    r = i[t++]
    e = cache.DNSM
    e.StuffioDN = cache.DNSM.StuffioDN + save.PlayerDATABASE[str(r)].Lv0[0]
return cache.DNSM.StuffioDN
</pre>

</details>

### `ClamBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<b>if i == 1:</b>
    return <i>CustomLists.Spelunky[28 = ClamBonuses][round(t + 9)]</i>
        <i>* save.Menagerie[5][floor(t)]</i>
<i>elif</i> t == 999<i>:</i>
    <i>return</i> 1
<i>elif</i> t == 3<i>:</i>
    <i>return</i> WorkbenchStuff(&quot;MultiKillTOTAL&quot;, 0, 0) / 1000
        * CustomLists.Spelunky[28 = ClamBonuses][floor(t)]
        * save.OptionsListAccount[round(t + 455)]
else<b>:</b>
    <b>return</b> CustomLists.Spelunky[28 = ClamBonuses][floor(t)]
        * save.OptionsListAccount[round(t + 455)]
</pre>

</details>

### `ClamPearlValue`

- **Added** Thingies("ClamBonuses", 1, 1), as a percentage bonus
  <br>`* (1 + Thingies("ClamBonuses", 1, 1) / 100)`
- **Added** Thingies("ClamBonuses", 8, 1) and save.Menagerie[0][8], as a percentage bonus
  <br>`* (1 + Thingies("ClamBonuses", 8, 1) * save.Menagerie[0][8] / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + Thingies(&quot;ClamBonuses&quot;, 0, 0))
    * (1 + Thingies(&quot;ClamBonuses&quot;, 3, 0) / 100)
    * (1 + Thingies(&quot;ClamBonuses&quot;, 7, 0) / 100)
    <b>* (1 + Thingies(&quot;ClamBonuses&quot;, 1, 1) / 100)</b>
    <b>* (</b>
        <b>1</b>
        <b>+ Thingies(&quot;ClamBonuses&quot;, 8, 1)</b>
        <b>* save.Menagerie[0][8] / 100</b>
    <b>)</b>
</pre>

</details>

### `Clam_Cost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
OptionsListAccount_entry = save.OptionsListAccount[round(t + 455)]
<b>if i == 1:</b>
    return <i>&quot;111111111&quot;.split(&quot;&quot;)[floor(t)]</i>
<i>elif</i> t == 9<i>:</i>
    <i>return</i> 100000 * pow(10, save.OptionsListAccount[464])
<i>elif</i> t == 0<i>:</i>
    <i>return</i> 1
        / (1 + Thingies(&quot;ClamBonuses&quot;, 4, 0) / 100)
        <b>* (1 / (1 + Thingies(&quot;ClamBonuses&quot;, 3, 1) / 100))</b>
        <b>* (</b>
            <b>1</b>
            <b>/ (</b>
                <b>1</b>
                <b>+ save.Menagerie[5][floor(t)]</b>
                <b>* Thingies(&quot;ClamBonuses&quot;, 5, 1) / 100</b>
            <b>)</b>
        <b>)</b>
        * (1 / (1 + Thingies(&quot;ClamBonuses&quot;, 8, 0) / 100))
        * (pow(CustomLists.Spelunky[29 = Clam_Cost][floor(t)], OptionsListAccount_entry) + (3 * OptionsListAccount_entry + pow(OptionsListAccount_entry, 2.5)))
else<b>:</b>
    <b>return</b> 1
        / (1 + Thingies(&quot;ClamBonuses&quot;, 4, 0) / 100)
        <b>* (1 / (1 + Thingies(&quot;ClamBonuses&quot;, 3, 1) / 100))</b>
        <b>* (</b>
            <b>1</b>
            <b>/ (</b>
                <b>1</b>
                <b>+ save.Menagerie[5][floor(t)]</b>
                <b>* Thingies(&quot;ClamBonuses&quot;, 5, 1) / 100</b>
            <b>)</b>
        <b>)</b>
        * (1 / (1 + Thingies(&quot;ClamBonuses&quot;, 8, 0) / 100))
        * (
            Thingies(&quot;Clam_PearlUpgReq&quot;, t, 0) / 5 * pow(CustomLists.Spelunky[29 = Clam_Cost][floor(t)], OptionsListAccount_entry) + 2 * OptionsListAccount_entry + pow(OptionsListAccount_entry, 1.5)
        )
</pre>

</details>

### `CoralKidUpgBonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
OptionsListAccount_entry = save.OptionsListAccount[round(427 + t)]
if t == 0:
    return 10 * OptionsListAccount_entry
elif t == 1:
    return round(2 * OptionsListAccount_entry)
elif t == 2:
    return OptionsListAccount_entry / (25 + OptionsListAccount_entry) * 20
elif t == 3:
    return round(OptionsListAccount_entry)
elif t == 4:
    return round(2 * OptionsListAccount_entry)
<b>elif t == 5:</b>
    <b>return OptionsListAccount_entry / (40 + OptionsListAccount_entry) * 100</b>
<b>elif t == 6:</b>
    <b>return round(100 * save.OptionsListAccount[616])</b>
<b>elif t == 7:</b>
    <b>return round(10 * save.OptionsListAccount[617])</b>
<b>elif t == 8:</b>
    <b>return round(50 * save.OptionsListAccount[618])</b>
<b>elif t == 9:</b>
    <b>return round(</b>
        <b>125</b>
        <b>* save.OptionsListAccount[619]</b>
        <b>/ (save.OptionsListAccount[619] + 100)</b>
    <b>)</b>
<b>elif t == 10:</b>
    <b>return round(5 * save.OptionsListAccount[620])</b>
<b>elif t == 11:</b>
    <b>return round(save.OptionsListAccount[621])</b>
else:
    return <i>0</i>
</pre>

</details>

### `CoralKidUpgCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return</s>if t == 1<i>:</i>
    <i>return</i> 10000000 * pow(6, t) * pow(1.25, save.OptionsListAccount[round(427 + t)])
<i>elif t &lt; 6:</i>
    <i>return</i> 10000000 * pow(6, t) * pow(1.1, save.OptionsListAccount[round(427 + t)])
<b>elif t == 10</b>
    <b>or t == 11:</b>
    <b>return pow(5 + 2 * (t - 6), t - 6) * pow(1.85, save.OptionsListAccount[round(t - 6 + 616)])</b>
<b>else:</b>
    <b>return pow(7 + 2 * (t - 6), t - 6) * pow(1.13, save.OptionsListAccount[round(t - 6 + 616)])</b>
</pre>

</details>

### `ExtraInventory`

- **Added** Thingies("Have_bon_x", 0, 0), additive, 15 per unit
  <br>`+ 15 * Thingies("Have_bon_x", 0, 0)`
- **Added** Thingies("Have_bon_y", 0, 0), additive, 19 per unit
  <br>`+ 19 * Thingies("Have_bon_y", 0, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    3 * Summoning(&quot;EventShopOwned&quot;, 12, 0)
    + 8 * Thingies(&quot;Have_bon_f&quot;, 0, 0)
    <b>+ 15 * Thingies(&quot;Have_bon_x&quot;, 0, 0)</b>
    <b>+ 19 * Thingies(&quot;Have_bon_y&quot;, 0, 0)</b>
)
</pre>

</details>

### `ExtraStorage`

- **Added** Thingies("Have_bon_x", 0, 0), additive, 22 per unit
  <br>`+ 22 * Thingies("Have_bon_x", 0, 0)`
- **Added** Thingies("Have_bon_y", 0, 0), additive, 27 per unit
  <br>`+ 27 * Thingies("Have_bon_y", 0, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    12 * Summoning(&quot;EventShopOwned&quot;, 10, 0)
    + 16 * Summoning(&quot;EventShopOwned&quot;, 11, 0)
    + Summoning(&quot;VaultUpgBonus&quot;, 33, 0)
    <b>+ 22 * Thingies(&quot;Have_bon_x&quot;, 0, 0)</b>
    <b>+ 27 * Thingies(&quot;Have_bon_y&quot;, 0, 0)</b>
)
</pre>

</details>

### `LegendTalent_MaxLV`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.LgdTalDN</i> = CustomLists.LegendTalents[floor(t)][1]
if str(t) in [&quot;2&quot;, &quot;13&quot;, &quot;3&quot;, &quot;18&quot;, &quot;5&quot;]:
    <i>cache.DNSM.LgdTalDN =</i> floor(
        ResearchStuff(&quot;Grid_Bonus&quot;, 130, 1)
        + <i>cache.DNSM.LgdTalDN</i>
    )
elif str(t) in [&quot;9&quot;, &quot;23&quot;, &quot;33&quot;, &quot;1&quot;, &quot;16&quot;]:
    <i>cache.DNSM.LgdTalDN =</i> floor(
        ResearchStuff(&quot;Grid_Bonus&quot;, 131, 1)
        + <i>cache.DNSM.LgdTalDN</i>
    )
elif str(t) in [&quot;20&quot;, &quot;31&quot;, &quot;19&quot;, &quot;27&quot;, &quot;8&quot;]:
    <i>cache.DNSM.LgdTalDN =</i> floor(
        ResearchStuff(&quot;Grid_Bonus&quot;, 132, 1)
        + <i>cache.DNSM.LgdTalDN</i>
    )
elif str(t) in [&quot;34&quot;, &quot;30&quot;, &quot;29&quot;, &quot;6&quot;, &quot;26&quot;]:
    <i>cache.DNSM.LgdTalDN =</i> floor(
        ResearchStuff(&quot;Grid_Bonus&quot;, 152, 1)
        + <i>cache.DNSM.LgdTalDN</i>
    )
<i>if str(t) in &quot;35 33 36 0 20 31 15 32 6&quot;.split(&quot; &quot;)</i>
    <i>and MenagerieStuff(&quot;UnlockOwned&quot;, 19, 0) == 1</i>:
    <b>cache.DNSM.LgdTalDN = floor(3 + cache.DNSM.LgdTalDN)</b>
return <i>cache.DNSM.LgdTalDN</i>
</pre>

</details>

### `SneakSymbolChanceBase`

- **Added** Ninja("NLbonuses", 29, 0), as a percentage bonus, in 2 places
  <br>`* (1 + Ninja("NLbonuses", 29, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return if t &lt; 24 then 0.03 * max(1, 2 - t % 2)
    * pow(0.15, save.Spelunk[14][floor(t)])
    * (1 + Ninja(&quot;NLbonuses&quot;, 17, 0) / 100)
    <b>* (1 + Ninja(&quot;NLbonuses&quot;, 29, 0) / 100)</b>
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 34, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 7, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 53, 0) / 100) else 0.25
    * pow(0.3, save.Spelunk[14][floor(t)]) * pow(0.93, max(0, t - 24))
    * (1 + Ninja(&quot;NLbonuses&quot;, 17, 0) / 100)
    <b>* (1 + Ninja(&quot;NLbonuses&quot;, 29, 0) / 100)</b>
    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 34, 0) / 100)
    * (1 + Thingies(&quot;ZenithMarketBonus&quot;, 7, 0) / 100)
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 53, 0) / 100)
</pre>

</details>
