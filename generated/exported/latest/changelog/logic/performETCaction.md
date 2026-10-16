# performETCaction

1.22 → 1.23. *2 changed.*

### `DisableAutoMove`

- **Retuned** `Engine.engine.gameAttributes.PlayerAutoMoveTOGGLE  ->  save.PlayerAutoMoveTOGGLE`

<details><summary>the whole rule</summary>

<pre>
UserInfo_entry = str(save.UserInfo[0])
if save.PlayerAutoMoveTOGGLE == 1:
    t = save.PlayerMoveMaps[0]
    i = UserInfo_entry
    if t[i] != 3:
        t = save.PlayerMoveMaps[0]
        if t[UserInfo_entry] != 4:
            t = save.PlayerMoveMaps[0]
            e = t[UserInfo_entry] != 6
        else:
            e = false
    else:
        e = false
    if e:
        removeImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[332])
        save.PixelHelperActor[0].ActorEvents_29._UIinventory[332] = addImgInst(&quot;UIbuttons7.png&quot;)
        attachImageToActor(
            save.PixelHelperActor[0].ActorEvents_29._UIinventory[332],
            save.PixelHelperActor[0], 413, 480, 1
        )
        t = save.OtherPlayers
        e = t[UserInfo_entry]
        t = save.OtherPlayers
        e.ActorEvents_20._MouseClickX = t[UserInfo_entry].getXCenter()
        t = save.OtherPlayers
        e = t[UserInfo_entry].getXCenter() - 18
        save.PixelHelperActor[11].ActorEvents_112._Xcoord = round(e)
        t = save.PlayerMoveMaps[0]
        t[UserInfo_entry] = 1
        t = save.PlayerMoveMaps[2]
        i = UserInfo_entry
        temp = UserInfo_entry
        t[i] = save.OtherPlayers[temp].ActorEvents_20._PlayerNode
        <i>save.PlayerAutoMoveTOGGLE</i> = 0
        if save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] == 0:
            t = save.OtherPlayers
            t[UserInfo_entry].ActorEvents_20._TargetEnemy = null
</pre>

</details>

### `MonsterRespawnTimeReset`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if len(save.Tasks) != 0:
    <i>save.MonsterDefinitionsGET</i> = MonsterDefinitions.get()
    <i>save.MonsterDefinitionsGET</i> = FirebaseStorage.deepCopyMap(save.MonsterDefinitionsGET)
    if Language() &gt;= 0:
        t = CustomLists
        if &quot;MobNamesLANG&quot; not in t:
            t = CustomLists
            t.MobNamesLANG = LanguageLists2.MobNamesLANG()
        <b>e = save.MonsterDefinitionsGET</b>
        <b>e = keys(e)</b>
        s = len(e<s>= keys(save.MonsterDefinitionsGET</s>)<s>)</s>
        o = 0
        while o &lt; s:
            g = <i>e</i>[o++]
            t = cache.DNSM
            t.ItemLangNameDN = CustomLists.MobNamesLANG[0 = performETCaction].indexOf(save.MonsterDefinitionsGET[str(g)].Name)
            if cache.DNSM.ItemLangNameDN &gt;= 0:
                r = save.MonsterDefinitionsGET[str(g)]
                r.Name = CustomLists.MobNamesLANG[floor(Language() + 1)][floor(cache.DNSM.ItemLangNameDN)]
    <b>e = save.MonsterDefinitionsGET</b>
    <b>e = keys(e)</b>
    s = len(e<s>= keys(save.MonsterDefinitionsGET</s>)<s>)</s>
    o = 0
    while o &lt; s:
        g = <i>e</i>[o++]
        if g in CustomLists.RANDOlist[0]:
            t = save.MonsterDefinitionsGET[str(g)]
            t.RespawnTime = save.MonsterDefinitionsGET[str(g)].RespawnTime
… 201 unchanged lines
</pre>

</details>
