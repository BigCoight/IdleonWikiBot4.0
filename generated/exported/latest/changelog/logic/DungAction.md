# DungAction

1.22 → 1.23. *8 changed.*

### `ChopTree`

- **Retuned** `UserInfo_entry  ->  OtherPlayers_entry`
- **Added** `save.OtherPlayers`
- **Retuned** `save.OtherPlayers  ->  OtherPlayers_entry.ActorEvents_20._PlayerNode, in 4 places`
- **Retuned** `e[UserInfo_entry].ActorEvents_20._PlayerNode e = save.OtherPlayers s = e[UserInfo_entry].getXCenter  ->  OtherPlayers_entry.getXCenter, in 2 places`
- **Removed** `e = save.OtherPlayers, in 6 places`
- **Retuned** `e[UserInfo_entry].ActorEvents_20._PlayerDirection  ->  OtherPlayers_entry.ActorEvents_20._PlayerDirection, in 2 places`
- **Retuned** `e[UserInfo_entry].ActorEvents_20._PlayerNode  ->  OtherPlayers_entry.ActorEvents_20._PlayerNode, in 4 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText, in 3 places`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt, in 3 places`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup, in 3 places`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayEXPTYPE  ->  save.dummyDisplayEXPTYPE, in 6 places`
- **Retuned** `e = Engine.engine e.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup, in 3 places`

<details><summary>the whole rule</summary>

<pre>
<i>OtherPlayers_entry</i> = <b>save.OtherPlayers[</b>str(save.UserInfo[0])<b>]</b>
if t == 0:
    if i &gt;= 14:
        if randomInt(1, 1) == 1:
            <s>e = save.OtherPlayers</s>i = <i>OtherPlayers_entry.ActorEvents_20._PlayerNode</i>
            s = <i>OtherPlayers_entry.getXCenter</i>() - 16
            <s>e = save.OtherPlayers</s>s += 45 * (2 * <i>OtherPlayers_entry.ActorEvents_20._PlayerDirection</i> - 1)
            <s>e = save.OtherPlayers</s>DropSomething(&quot;PalmTreeD&quot;, 1, 0, 0, 0, i, 0, s, <i>OtherPlayers_entry.ActorEvents_20._PlayerNode</i>)
    else:
        <i>save.DummyText</i> = &quot;etcPixelDropLol&quot;
        <i>save.dummyDamageDealt</i> = 0
        <i>save.dummyDisplayPopup</i> = &quot;gold_hatchet_needed&quot;
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
elif t == 1:
    if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] &gt; -0.5:
        if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 3:
… 24 unchanged lines
                if &quot;frogBIG&quot; == cache.DNSM.DungActDN3:
                    getLastCreatedActor().setFilter([createHueFilter(90)])
        else:
            <i>save.DummyText</i> = &quot;etcPixelDropLol&quot;
            <i>save.dummyDamageDealt</i> = 0
            <i>save.dummyDisplayPopup</i> = cache.DNSM.DungActDN2 + &quot;_hatchet_needed&quot;
            <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
elif t == 2:
    if i &gt;= 17:
        if 0.8 + (i - 17) / 50 &gt; randomFloat():
            <s>e = save.OtherPlayers</s>i = <i>OtherPlayers_entry.ActorEvents_20._PlayerNode</i>
            s = <i>OtherPlayers_entry.getXCenter</i>() - 16
            <s>e = save.OtherPlayers</s>s += 45 * (2 * <i>OtherPlayers_entry.ActorEvents_20._PlayerDirection</i> - 1)
            <s>e = save.OtherPlayers</s>DropSomething(&quot;Tree7D&quot;, 1, 0, 0, 0, i, 0, s, <i>OtherPlayers_entry.ActorEvents_20._PlayerNode</i>)
    else:
        <i>save.DummyText</i> = &quot;etcPixelDropLol&quot;
        <i>save.dummyDamageDealt</i> = 0
        <i>save.dummyDisplayPopup</i> = &quot;platinum_hatchet_needed&quot;
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
        createRecycledActor(
            getActorType(34), 8, 457, 2
        )
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
</pre>

</details>

### `Dungeon3`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return</s>save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)] = if t == -999 then 0 else if t &lt; 0
    then max(0, save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)] + t)
    else save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)] + 1
<b>return save.PixelHelperActor[9].ActorEvents_498._GenINFO[98][floor(i)]</b>
</pre>

</details>

### `Fishing`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>return (</s>if Dungon() == 3<i>:</i>
    <i>save.PopupType</i> = 6
    <i>save.DummyNumber4</i> = 1
    <i>save.DummyText2</i> = &quot;Fish1&quot;
    <s>, randomFloat() &lt; 0.6 and Engine.engine.gameAttributes.DummyNumber4 = 2, Engine.engine.gameAttributes.DummyText2 = &quot;Fish3&quot;)</s>
    <s>else (</s>
        <s>Engine.engine.gameAttributes.PopupType = 6, Engine.engine.gameAttributes.DummyNumber4 = 2, Engine.engine.gameAttributes.DummyText2 = &quot;Fish2&quot;,</s>if randomFloat() &lt; 0.6<i>:</i>
        <i>save.DummyNumber4 = 2</i>
        <i>save.DummyText2 = &quot;Fish3&quot;</i>
<i>else:</i>
    <i>save.PopupType = 6</i>
    <i>save.DummyNumber4 = 2</i>
    <i>save.DummyText2 = &quot;Fish2&quot;</i>
    <i>if randomFloat() &lt; 0.6:</i>
        <i>save.DummyNumber4</i> = 1
        <i>save.DummyText2</i> = &quot;Fish1&quot;
    <i>elif</i> randomFloat() &lt; 0.2
        and getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 28<i>:</i>
        <i>save.DummyNumber4</i> = 5
        <i>save.DummyText2</i> = &quot;Fish4&quot;
    <i>elif</i> randomFloat() &lt; 0.6<i>:</i>
        <i>save.DummyNumber4</i> = -1
        <i>save.DummyText2</i> = &quot;FishM&quot;<s>),</s>
createRecycledActor(
    getActorType(40), t, i, 0
)
<i>return</i> FirebaseStorage.partyOther(
    &quot;D2fish&quot;,
    round(save.DummyNumber4), round(t), round(i)
)
<s>)</s>
</pre>

</details>

### `MineGold`

- **Removed** `"Null", in 5 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayEXPTYPE  ->  save.dummyDisplayEXPTYPE, in 2 places`

<details><summary>the whole rule</summary>

<pre>
return if t &gt;= 13 then if randomInt(1, 4) == 1
    then (
        save.MonsterHP[floor(i)] = 0,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        CreateMonster(&quot;rocky&quot;, i, s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            &quot;StatusMultiCombat&quot;,
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        FirebaseStorage.partyOther(&quot;D2rok&quot;, i, round(s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 6) == 1 and <b>(</b>save.MonsterHP[floor(i)] = <s>&quot;Null&quot;</s>0<b>)</b>
    else <i>(</i>
        <i>save.DummyText</i> = <s>&quot;Null&quot;</s>&quot;etcPixelDropLol&quot;,
        <i>save.dummyDamageDealt</i> = <s>&quot;Null&quot;</s>0,
        <i>save.dummyDisplayPopup</i> = <s>&quot;Null&quot;</s>&quot;gold_pickaxe_needed&quot;,
        <i>save.dummyDisplayEXPTYPE</i> = <s>&quot;Null&quot;</s>&quot;Null&quot;,
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
    <b>)</b>
</pre>

</details>

### `MineIron`

- **Removed** `"Null", in 5 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayEXPTYPE  ->  save.dummyDisplayEXPTYPE, in 2 places`

<details><summary>the whole rule</summary>

<pre>
return if t &gt;= 10 then if randomInt(1, 7) == 1
    then (
        save.MonsterHP[floor(i)] = 0,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        CreateMonster(&quot;rocky&quot;, i, s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            &quot;StatusMultiCombat&quot;,
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        FirebaseStorage.partyOther(&quot;D2rok&quot;, i, round(s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 5) == 1 and <b>(</b>save.MonsterHP[floor(i)] = <s>&quot;Null&quot;</s>0<b>)</b>
    else <i>(</i>
        <i>save.DummyText</i> = <s>&quot;Null&quot;</s>&quot;etcPixelDropLol&quot;,
        <i>save.dummyDamageDealt</i> = <s>&quot;Null&quot;</s>0,
        <i>save.dummyDisplayPopup</i> = <s>&quot;Null&quot;</s>&quot;iron_pickaxe_needed&quot;,
        <i>save.dummyDisplayEXPTYPE</i> = <s>&quot;Null&quot;</s>&quot;Null&quot;,
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
    <b>)</b>
</pre>

</details>

### `MinePlat`

- **Removed** `"Null", in 5 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayEXPTYPE  ->  save.dummyDisplayEXPTYPE, in 2 places`

<details><summary>the whole rule</summary>

<pre>
UserInfo_entry = str(save.UserInfo[0])
return if t &gt;= 16 then if Dungon() == 3 then 0.8 + (t - 16)
    / 60 &gt; randomFloat()
    and (e = save.OtherPlayers, t = UserInfo_entry, i = e[t].ActorEvents_20._PlayerNode, e = save.OtherPlayers, t = UserInfo_entry, s = e[t].getXCenter() - 16, e = save.OtherPlayers, t = UserInfo_entry, s += 45 * (2 * e[t].ActorEvents_20._PlayerDirection - 1), e = save.OtherPlayers, t = UserInfo_entry, DropSomething(&quot;PlatD&quot;, 1, 0, 0, 0, i, 0, s, e[t].ActorEvents_20._PlayerNode)) else if randomInt(1, 3) == 1
    then (
        save.MonsterHP[floor(i)] = 0,
        e = save.OtherPlayers, t = UserInfo_entry, i = e[t].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers, t = UserInfo_entry,
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers, t = UserInfo_entry,
        CreateMonster(&quot;rocky&quot;, i, s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            &quot;StatusMultiCombat&quot;,
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers, t = UserInfo_entry, i = round(e[t].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers, t = UserInfo_entry,
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers, t = UserInfo_entry,
        FirebaseStorage.partyOther(&quot;D2rok&quot;, i, round(s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 8) == 1 and <b>(</b>save.MonsterHP[floor(i)] = <s>&quot;Null&quot;</s>0<b>)</b>
    else <i>(</i>
        <i>save.DummyText</i> = <s>&quot;Null&quot;</s>&quot;etcPixelDropLol&quot;,
        <i>save.dummyDamageDealt</i> = <s>&quot;Null&quot;</s>0,
        <i>save.dummyDisplayPopup</i> = <s>&quot;Null&quot;</s>&quot;platinum_pickaxe_needed&quot;,
        <i>save.dummyDisplayEXPTYPE</i> = <s>&quot;Null&quot;</s>&quot;Null&quot;,
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
    <b>)</b>
</pre>

</details>

### `MineVoid`

- **Removed** `"Null", in 5 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText`
- **Retuned** `Engine.engine.gameAttributes.dummyDamageDealt  ->  save.dummyDamageDealt`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayPopup  ->  save.dummyDisplayPopup`
- **Retuned** `Engine.engine.gameAttributes.dummyDisplayEXPTYPE  ->  save.dummyDisplayEXPTYPE, in 2 places`

<details><summary>the whole rule</summary>

<pre>
return if t &gt;= 19 then if randomInt(1, 2) == 1
    then (
        save.MonsterHP[floor(i)] = 0,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]), i = e[t].ActorEvents_20._PlayerNode,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        CreateMonster(&quot;rocky&quot;, i, s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)),
        AddStatusToMonster(
            &quot;StatusMultiCombat&quot;,
            getLastCreatedActor(), 10000
        ),
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]), i = round(e[t].ActorEvents_20._PlayerNode),
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        s = e[t].getXCenter() - 30,
        e = save.OtherPlayers,
        t = str(save.UserInfo[0]),
        FirebaseStorage.partyOther(&quot;D2rok&quot;, i, round(s + 60 * (2 * e[t].ActorEvents_20._PlayerDirection - 1)), 0)
    )
    else randomInt(1, 10) == 1 and <b>(</b>save.MonsterHP[floor(i)] = <s>&quot;Null&quot;</s>0<b>)</b>
    else <i>(</i>
        <i>save.DummyText</i> = <s>&quot;Null&quot;</s>&quot;etcPixelDropLol&quot;,
        <i>save.dummyDamageDealt</i> = <s>&quot;Null&quot;</s>0,
        <i>save.dummyDisplayPopup</i> = <s>&quot;Null&quot;</s>&quot;dementia_pickaxe_needed&quot;,
        <i>save.dummyDisplayEXPTYPE</i> = <s>&quot;Null&quot;</s>&quot;Null&quot;,
        createRecycledActor(
            getActorType(34), 8, 457, 2
        ),
        <i>save.dummyDisplayEXPTYPE</i> = &quot;Null&quot;
    <b>)</b>
</pre>

</details>

### `SwitchActivated`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>SceneEvents_n_value = getValueForScene(</s>
    <s>save.SceneEvents_n, &quot;_RoomID&quot;</s>
<s>) == 14</s>
<s>SceneEvents_n_value2 = getValueForScene(</s>
    <s>save.SceneEvents_n, &quot;_RoomID&quot;</s>
<s>) == 25</s>
if Dungon() == 2
    and (<i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 25</i> or <i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 14</i>):
    i = 0
    cache.DNSM.DungActDN = 0
    s = getActorsOfType(getActorType(44))
    while i &lt; len(s):
        e = s[i]
        i += 1
        if not (null == e
            or e.dead
            or e.recycled
            or not (<i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 25</i> and &quot;Quest54&quot; == e.ActorEvents_44._DropType or <i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 14</i> and &quot;Quest53&quot; == e.ActorEvents_44._DropType)):
            e = cache.DNSM
            e.DungActDN = cache.DNSM.DungActDN + 1
    if <i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 25</i>
        and cache.DNSM.DungActDN == 25
        or <i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 14</i>
        and cache.DNSM.DungActDN == 20 * ceil(save.NONdummies[24] / 5):
        if save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] &lt; 2:
            <s>e = Engine.engine</s>
            t = DungeonCalc(&quot;DungeonScoreAdd&quot;, 30000)
        else:
            <s>e = Engine.engine</s>
            t = DungeonCalc(&quot;DungeonScoreAdd&quot;, 15000)
        <i>save.DummyNumberSafe</i> = t
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
    else:
        i = 0
… 13 unchanged lines
        if not (null == e
            or e.dead
            or e.recycled):
            if <i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 25</i>:
                if &quot;Quest54&quot; == e.ActorEvents_44._DropType:
                    recycleActor(e)
            elif <i>getValueForScene(save.SceneEvents_n, &quot;_RoomID&quot;) == 14</i>
                and &quot;Quest53&quot; == e.ActorEvents_44._DropType:
                recycleActor(e)
    if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 0:
        save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] = 1
    else:
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[1] = 0
</pre>

</details>
