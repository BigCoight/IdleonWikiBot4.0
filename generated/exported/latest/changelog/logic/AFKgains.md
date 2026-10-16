# AFKgains

1.22 → 1.23. *10 changed.*

### `CATCHING`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
… 61 unchanged lines
</pre>

</details>

### `CHOPPIN`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
… 61 unchanged lines
</pre>

</details>

### `COOKING`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    s = round(<i>GlobalTime_value</i>)
    i.Time = s
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
… 46 unchanged lines
</pre>

</details>

### `DIVINITY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
    i = cache.DNSM.AFKrewMapz
    i.Divinity_PTS = cache.DNSM.AFKrewMapz.Time / 3600
        * AFKgainrates(&quot;Divinity&quot;)
        * Divinity(
            &quot;DivPTSPerHr&quot;,
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
        )
    i = cache.DNSM.AFKrewMapz
    i.Divinity_Exp = cache.DNSM.AFKrewMapz.Time / 3600
        * AFKgainrates(&quot;Divinity&quot;)
        * Divinity(
            &quot;DivPerHr_EXP&quot;,
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
        )
</pre>

</details>

### `FIGHTING`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
… 60 unchanged lines
        e += 1
        cache.DNSM.AFKrewMapz[str(t[0])] = t[1]
    if save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0:
        <s>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player &gt; 3599</s>
        if save.CharacterClass == 14
            and save.OptionsListAccount[367] == 1
            and GlobalTime_value <b>&gt; 3599</b>:
            i = cache.DNSM.AFKrewMapz
            i.Quest97 = floor(<i>GlobalTime_value</i> / 3600 + max(0, Summoning2(&quot;MeritocBonusz&quot;, 19, 0) / 100 * min(48, <i>GlobalTime_value</i> / 3600)))
        if save.CharacterClass == 29
            and save.OptionsListAccount[401] == 1
            and GlobalTime_value <b>&gt; 3599</b>:
            i = cache.DNSM.AFKrewMapz
            i.Quest96 = floor(<i>GlobalTime_value</i> / 3600 + max(0, Summoning2(&quot;MeritocBonusz&quot;, 19, 0) / 100 * min(48, <i>GlobalTime_value</i> / 3600)))
        if save.CharacterClass == 40
            and save.OptionsListAccount[452] == 1
            and GlobalTime_value <b>&gt; 3599</b>:
            i = cache.DNSM.AFKrewMapz
            i.Quest101 = floor(<i>GlobalTime_value</i> / 3600 + max(0, Summoning2(&quot;MeritocBonusz&quot;, 19, 0) / 100 * min(48, <i>GlobalTime_value</i> / 3600)))
    cache.DNSM[&quot;%_Chance_for_a_Card&quot;] = 777
</pre>

</details>

### `FISHING`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
… 69 unchanged lines
</pre>

</details>

### `LABORATORY`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
… 23 unchanged lines
</pre>

</details>

### `MINING`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 120:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    if prayersReal(2, 1) &gt; 2:
        i = cache.DNSM.AFKrewMapz
        i.Time = min(cache.DNSM.AFKrewMapz.Time, 36000)
… 61 unchanged lines
</pre>

</details>

### `Nothing`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<b>if</b> GlobalTime_value <s>= (</s>
    <s>save.TimeAway.GlobalTime</s>
    <s>- save.TimeAway.Player</s>
<s>) / 3600</s>
<s>save.TimeAway.GlobalTime - save.TimeAway.Player</s>&gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * <b>(</b>GlobalTime_value <b>/ 3600)</b>, SkillStats(&quot;WorshipChargeMax&quot;))<s>)</s>
if (save.CurrentMap == 72 or save.OptionsListAccount[184] &gt; 0.5)
    and <i>GlobalTime_value</i> &gt; 3599:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    i = cache.DNSM.AFKrewMapz
    i.Nothing_Hrs = floor(GlobalTime_value <b>/ 3600</b>)
    if randomFloat() &lt; floor(GlobalTime_value <b>/ 3600</b>) / 100000:
        cache.DNSM.AFKrewMapz.Trophy18 = 1
</pre>

</details>

### `Paying_Respect`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
i.AFKrewMapz = s
s = []
<b>GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player</b>
i = <i>cache.DNSM</i>
cache.DNSM.AFKrewDL1 = s
cache.DNSM.AFKrewDN1 = 0
<b>if</b> save.TimeAway.Player &lt; 10000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 200000000<i>:</i>
    <i>i = save.TimeAway</i>
    <i>i.Player</i> = save.TimeAway.GlobalTime
<i>if GlobalTime_value</i> &gt; 120<i>:</i>
    AFKcode(&quot;AnvilPA&quot;, <i>GlobalTime_value</i>)
    <i>if</i> save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0<i>:</i>
        save.PlayerStuff[0] = min(save.PlayerStuff[0] + SkillStats(&quot;WorshipSpeed&quot;) * (<i>GlobalTime_value</i> / 3600), SkillStats(&quot;WorshipChargeMax&quot;))
<s>)</s>if <i>GlobalTime_value</i> &gt; 3599:
    i = cache.DNSM.AFKrewMapz
    i.Time = round(<i>GlobalTime_value</i>)
    i = cache.DNSM.AFKrewMapz
    i.Monument_Hrs = floor(
        <i>GlobalTime_value</i> / 3600
        * (1 + Holes(&quot;MonumentHRbonusPCT&quot;, 0, 0) / 100)
        * Holes(&quot;MonumentHRbonusMULTI&quot;, 0, 0)
    )
</pre>

</details>
