# performETCaction

1.26 → 1.27. *1 changed.*

### `MonsterRespawnTimeReset`

- **Retuned** `t.MobNamesLANG  ->  i.MobNamesLANG`
- **Retuned** `t.ItemLangNameDN  ->  i.ItemLangNameDN`
- **Retuned** `r  ->  temp, in 3 places`
- **Retuned** `r.Name  ->  temp.Name`
- **Retuned** `t.RespawnTime  ->  i.RespawnTime, in 10 places`
- **Retuned** `r.RespawnTime  ->  temp.RespawnTime, in 2 places`
- **Retuned** `save.MonsterDefinitionsGET.caveC t.RespawnTime  ->  save.MonsterDefinitionsGET.caveD i.RespawnTime`
- **Retuned** `t.MonsterHPTotal  ->  i.MonsterHPTotal`
- **Retuned** `t.Defence  ->  i.Defence, in 4 places`

<details><summary>the whole rule</summary>

<pre>
… 4 unchanged lines
        i = CustomLists
        if &quot;MobNamesLANG&quot; not in i:
            i = CustomLists
            <i>i.MobNamesLANG</i> = LanguageLists2.MobNamesLANG()
        e = save.MonsterDefinitionsGET
        e = keys(e)
        r = len(e)
        u = 0
        while u &lt; r:
            g = e[u++]
            i = cache.DNSM
            <i>i.ItemLangNameDN</i> = CustomLists.MobNamesLANG[0 = performETCaction].indexOf(save.MonsterDefinitionsGET[str(g)].Name)
            if cache.DNSM.ItemLangNameDN &gt;= 0:
                <i>temp</i> = save.MonsterDefinitionsGET[str(g)]
                <i>temp.Name</i> = CustomLists.MobNamesLANG[floor(Language() + 1)][floor(cache.DNSM.ItemLangNameDN)]
    e = save.MonsterDefinitionsGET
    e = keys(e)
    r = len(e)
    u = 0
    while u &lt; r:
        g = e[u++]
        if g in CustomLists.RANDOlist[0]:
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
… 7 unchanged lines
                    ) / 100
                )
        elif g in CustomLists.RANDOlist[1]:
            <i>temp</i> = save.MonsterDefinitionsGET[str(g)]
            <i>temp.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
… 8 unchanged lines
                )
        elif g in CustomLists.RANDOlist[15]:
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
… 6 unchanged lines
                    ) / 100
                )
        elif g in CustomLists.DeathNoteMobs[3]:
            <i>temp</i> = save.MonsterDefinitionsGET[str(g)]
            <i>temp.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
… 7 unchanged lines
                )
        elif g in CustomLists.DeathNoteMobs[4]:
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
… 8 unchanged lines
                )
        elif g in CustomLists.DeathNoteMobs[5]:
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / (
                    1
                    + (
… 8 unchanged lines
                )
        elif &quot;caveB&quot; == g:
            i = save.MonsterDefinitionsGET.caveB
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET.caveB.RespawnTime
                / (
                    1
                    + (
… 8 unchanged lines
                )
        elif &quot;caveC&quot; == g:
            i = save.MonsterDefinitionsGET.caveC
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET.caveC.RespawnTime
                / (
                    1
                    + (
… 8 unchanged lines
                    ) / 100
                )
        elif &quot;caveD&quot; == g:
            <i>i</i> = <i>save.MonsterDefinitionsGET.caveD</i>
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET.caveD.RespawnTime
                / (
                    1
                    + (
… 4 unchanged lines
        elif g in CustomLists.DeathNoteMobs[6]:
            if len(save.Spelunk) != 0:
                i = save.MonsterDefinitionsGET[str(g)]
                <i>i.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                    / (
                        1
                        + (
… 12 unchanged lines
        elif &quot;fm_rat&quot; == g
            and len(save.RoyalG) != 0:
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.RespawnTime</i> = RoyalG(&quot;RatResp&quot;, 0, 0)
        i = save.MonsterDefinitionsGET.riftAll
        <i>i.RespawnTime</i> = RiftStuff(&quot;mobRespBase&quot;, 0)
            / (
                1
                + (
… 11 unchanged lines
            and prayersReal(7, 1) == 0
            and prayersReal(8, 1) == 0):
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.MonsterHPTotal</i> = save.MonsterDefinitionsGET[str(g)].MonsterHPTotal
                * (
                    1
                    + (
… 4 unchanged lines
                )
        if save.NONdummies[55] &gt; 0:
            i = save.MonsterDefinitionsGET[str(g)]
            <i>i.RespawnTime</i> = save.MonsterDefinitionsGET[str(g)].RespawnTime
                / max(
                    1, 1
                    + Talent(2, 47 = BOSSING VAIN)
… 4 unchanged lines
            g.MonsterHPTotal = Thingies(&quot;Clamz_HP&quot;, 0, 0)
    if len(save.Holes) != 0:
        i = save.MonsterDefinitionsGET.Motherlode
        <i>i.Defence</i> = Holes(&quot;MotherlodeEffBase&quot;, 0, 0)
        i = save.MonsterDefinitionsGET.Bug14
        <i>i.Defence</i> = Holes(&quot;MotherlodeEffBase&quot;, 1, 0)
        i = save.MonsterDefinitionsGET.MotherlodeTREE
        <i>i.Defence</i> = Holes(&quot;MotherlodeEffBase&quot;, 2, 0)
        i = save.MonsterDefinitionsGET.MotherlodeFISH
        <i>i.Defence</i> = Holes(&quot;MotherlodeEffBase&quot;, 3, 0) / 4
        CustomMaps.FishPools.MotherlodeFISH[3][0] = Holes(&quot;MotherlodeEffBase&quot;, 3, 0) / 4
        CustomMaps.FishPools.MotherlodeFISH[3][1] = Holes(&quot;MotherlodeEffBase&quot;, 3, 0) / 4 + 100
        CustomMaps.FishPools.MotherlodeFISH[3][2] = Holes(&quot;MotherlodeEffBase&quot;, 3, 0) / 4 + 200
changemonsterDEF()
</pre>

</details>
