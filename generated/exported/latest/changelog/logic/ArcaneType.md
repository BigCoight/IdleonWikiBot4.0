# ArcaneType

1.22 → 1.23. *2 changed.*

### `Arcane_DMG`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<b>cache.DNSM.ACzWepAtk = 0</b>
<b>if &quot;EquipmentWandsArc&quot; in str(save.EquipmentOrder[0][1]):</b>
    <b>i = str(save.EquipmentOrder[0][1])</b>
    <b>cache.DNSM.ACzWepAtk = save.ItemDefinitionsGET[i].Weapon_Power + save.EquipmentMap[0][1].Weapon_Power</b>
return (
    <s>cache.DNSM.ACzWepAtk = 0,</s>
    <s>&quot;EquipmentWandsArc&quot; in str(save.EquipmentOrder[0][1])</s>
    <s>and (</s>
        <s>i = str(save.EquipmentOrder[0][1]),</s>
        <s>i = save.ItemDefinitionsGET[i].Weapon_Power</s>
        <s>+ save.EquipmentMap[0][1].Weapon_Power,</s>
        <s>cache.DNSM.ACzWepAtk = i</s>
    <s>),</s>
    <s>(</s>
    5
    + ArcaneType(&quot;ArcaneUpgBonus&quot;, 0, 0)
    + ArcaneType(&quot;ArcaneUpgBonus&quot;, 6, 0)
    + ArcaneType(&quot;ArcaneUpgBonus&quot;, 15, 0)
    + ArcaneType(&quot;ArcaneUpgBonus&quot;, 36, 0)
    + ArcaneType(&quot;ArcaneUpgBonus&quot;, 50, 0)
)
    * (
        1
        + Talent(1, 590 = GHASTLY POWER)
        * (ArcaneType(&quot;ArcaneUpgTotal&quot;, 0, 0) / 100) / 100
    )
    * pow(1.04, max(0, cache.DNSM.ACzWepAtk))
    * (1 + Talent(1, 585 = ARCANIST FORM) / 100)
    * (
        1
        + (
            ArcaneType(&quot;ArcaneUpgBonus&quot;, 12, 0) * getLOG(save.OptionsListAccount[388])
            + ArcaneType(&quot;ArcaneUpgBonus&quot;, 4, 0)
            + ArcaneType(&quot;ArcaneUpgBonus&quot;, 24, 0)
            + ArcaneType(&quot;ArcaneUpgBonus&quot;, 31, 0)
            + ArcaneType(&quot;ArcaneUpgBonus&quot;, 42, 0)
            + ArcaneType(&quot;ArcaneUpgBonus&quot;, 53, 0)
        ) / 100
    )
    * (1 + EtcBonus(&quot;93&quot; = % ARCANIST DMG) / 100)
<s>)</s>
</pre>

</details>

### `NBLB_bubbleLVrangeDisp`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>save.DummyNumber</i> = max(1, MainframeBonus(3) - 1)
<i>if</i> t != 0<i>:</i>
    <i>save.DummyNumber</i> = round(save.DummyNumber + 1)
    <i>if</i> save.BundlesReceived.bun_s == 1<i>:</i>
        <i>save.DummyNumber</i> = round(save.DummyNumber + 3)
        <i>if</i> MainframeBonus(3) &gt; 0.5<i>:</i>
            <i>save.DummyNumber</i> = round(save.DummyNumber + 1)
    <i>if</i> Summoning(&quot;EventShopOwned&quot;, 2, 0) == 1<i>:</i>
        <i>save.DummyNumber</i> = round(save.DummyNumber + 2)
    <i>if</i> getbonus2(1, 598, -1) &gt;= 1<i>:</i>
        <i>save.DummyNumber</i> = round(save.DummyNumber + 3)
<i>return</i> round(save.DummyNumber)<s>)</s>
</pre>

</details>
