# WorkbenchStuff

1.22 → 1.23. *1 added, 6 changed.*

**New rules (1):** `ExtraConEXPmulti`

### `ExtraBuildSPDmulti`

- **Added** MenagerieStuff("ConstBuildBONUSES", 0, 0), as a percentage bonus
  <br>`* (1 + MenagerieStuff("ConstBuildBONUSES", 0, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + ResearchStuff(&quot;SmallCogBonusTOTAL&quot;, 1, 0) / 100)
    * (1 + Companions(157 = Mechanical Mouse) / 100)
    <b>* (1 + MenagerieStuff(&quot;ConstBuildBONUSES&quot;, 0, 0) / 100)</b>
    * max(1, RoyalG(&quot;OutpostROGbon&quot;, 0, 0))
</pre>

</details>

### `ExtraFlaggyRatemulti`

- **Added** MenagerieStuff("ConstBuildBONUSES", 2, 0), as a percentage bonus
  <br>`* (1 + MenagerieStuff("ConstBuildBONUSES", 2, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + ResearchStuff(&quot;SmallCogBonusTOTAL&quot;, 0, 0) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 89, 0) / 100)
    <b>* (1 + MenagerieStuff(&quot;ConstBuildBONUSES&quot;, 2, 0) / 100)</b>
    * (1 + 10 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b3&quot;) / 100)
</pre>

</details>

### `ExtraMaxLvAtom`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if t == 50:
    return round(
        2 * save.Atoms[5]
        + WorkbenchStuff(&quot;ConstMasteryBonus&quot;, 6, 0)
        + 100 * Holes(&quot;GambitBonuses&quot;, 9, 0)
    )
elif t == 101:
    return WorkbenchStuff(&quot;ConstMasteryBonus&quot;, 4, 0)
elif t == 100:
    return if i &gt;= 18 and save.Spelunk[4][6] &gt; i - 18
        then round(
            WorkbenchStuff(&quot;ConstMasteryBonus&quot;, 5, 0) + 100
            + SushiStuff(&quot;RoG_BonusQTY&quot;, 58, 0)
            <b>+ MenagerieStuff(&quot;BoostQTY&quot;, 5, 0)</b>
        )
        else round(
            WorkbenchStuff(&quot;ConstMasteryBonus&quot;, 5, 0)
            + SushiStuff(&quot;RoG_BonusQTY&quot;, 58, 0)
            <b>+ MenagerieStuff(&quot;BoostQTY&quot;, 5, 0)</b>
        )
elif t == 15:
    return WorkbenchStuff(&quot;ConstMasteryBonus&quot;, 3, 0)
else:
    return 0
</pre>

</details>

### `ExtraPrinting`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if MainframeBonus(1) == 2<i>:</i>
    s = &quot;Laboratory&quot; == save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
        or Divinity(&quot;Bonus_MAJOR&quot;, t, 2) == 1
<s>)</s>else<b>:</b>
    s = false
<s>,</s>if s<i>:</i>
    <i>return</i> if Divinity(&quot;Bonus_MAJOR&quot;, t, 3) == 1 then 6
        * WorkbenchStuff(&quot;AdditionExtraPrinting&quot;, 0, 0) else 2
        * WorkbenchStuff(&quot;AdditionExtraPrinting&quot;, 0, 0)
<i>elif</i> Divinity(&quot;Bonus_MAJOR&quot;, t, 3) == 1<i>:</i>
    <i>return</i> 3 * WorkbenchStuff(&quot;AdditionExtraPrinting&quot;, 0, 0)
else<b>:</b>
    <b>return</b> WorkbenchStuff(&quot;AdditionExtraPrinting&quot;, 0, 0)<s>)</s>
</pre>

</details>

### `OverkillQTY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 6 unchanged lines
cache.DNSM.OKqtyZZ = s
e = 0
while e &lt; 8:
    <s>if</s>i = e
    <b>e</b> +<i>= 1</i>
    <i>if i</i> == 7:
        <i>save.DummyNumber5</i> = 0
        for s in range(len(CustomLists.NinjaInfo[30 = OverkillQTY])):
            <b>save.DummyNumber4 = save.Ninja[105][s]</b>
            s = Engine.engine
            <s>r.gameAttributes.DummyNumber4 = save.Ninja[105][s]</s>
            <s>s = Engine.engine</s>
            <s>s.gameAttributes.DummyNumber5 =</s>save.DummyNumber5 +<b>=</b> WorkbenchStuff(
                &quot;DeathNoteRank&quot;,
                save.DummyNumber4, 7842
            )
    else:
        cache.DNSM.OKqtyZZdn1 = i
        <i>save.DummyNumber5</i> = 0
        for <i>r</i> in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)])):
            <s>s = Engine.engine</s>temp = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)][<i>r</i>])
            <i>save.DummyNumber3</i> = temp
            <i>save.DummyNumber4</i> = 0
            if save.DummyNumber3 &gt;= 0:
                <i>save.DummyNumber4</i> = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0] - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                s = save.PlayerDATABASE
                <i>r</i> = keys(s)
                <b>temp = len(r</b>)
                o = 0
                while o &lt; temp:
                    s = <i>r</i>[o++]
                    if save.UserInfo[0] != s:
                        <s>Engine.engine.gameAttributes.DummyNumber4 =</s>save.DummyNumber4 +<b>=</b> (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(s)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            s = Engine.engine
            <s>s.gameAttributes.DummyNumber5 =</s>save.DummyNumber5 +<b>=</b> WorkbenchStuff(
                &quot;DeathNoteRank&quot;,
                save.DummyNumber4, 0
            )
    cache.DNSM.OKqtyZZ.push(save.DummyNumber5)
return 0
</pre>

</details>

### `PlayerConExp`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 17 unchanged lines
            + max(0, 0.5 * (save.PostOfficeInfo[3][17][0] - 100))
        ) / 100
    )
    * <b>WorkbenchStuff</b>(<i>&quot;ExtraConEXPmulti&quot;</i>, <i>0</i>, 0)<s>/ 100)</s>
    else (
        cache.DNSM.ConstructDN2 = 0,
        (
… 22 unchanged lines
        + Summoning(&quot;VotingBonusz&quot;, 18, 0),
        u = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]), o = (1 + (s + (r + (temp + max(0, 0.5 * (u[i].PostOfficeInfo[17][0] - 100))))) / 100)
        * <b>WorkbenchStuff</b>(<i>&quot;ExtraConEXPmulti&quot;</i>, 0<i>, 0</i>), e.ConstructDN2 = o,
        e = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]), &quot;45&quot; in e[i].PersonalValuesMap.StarSign
        and (
… 8 unchanged lines
</pre>

</details>
