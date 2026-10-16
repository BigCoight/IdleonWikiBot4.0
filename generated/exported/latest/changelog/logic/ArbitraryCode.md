# ArbitraryCode

1.22 → 1.23. *6 changed.*

### `AddChatMessage`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 207 unchanged lines
            if save.OptionsListAccount[102] &lt; 10:
                save.OptionsListAccount[29] = 0
            save.OptionsListAccount[102] += 11
            <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
            <i>save.DummyNumber</i> = 15
            <i>save.DummyText2</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;I_just_reset_your_Event_progress!_Go_collect_50_gifts_again,_and_get_+1_Event_Plays_for_doing_so!&quot;, 480, 50))
        elif &quot;q&quot; == save.DummyList[2]:
            if save.OptionsListAccount[102] &lt; 10:
                save.Research[7][2] = ResearchStuff(&quot;RollsPerDay&quot;, 0, 0)
            save.OptionsListAccount[102] += 6
            <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
            <i>save.DummyNumber</i> = 15
            <i>save.DummyText2</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;I_just_reset_your_daily_Research_Observation_Attempts!_Good_luck!&quot;, 480, 50))
    elif len(str(save.DummyList[2])) == 1:
        <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
        <i>save.DummyNumber</i> = 5
        <i>save.DummyText2</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;You&#x27;ve_already_gotten_enough_rewards_today!&quot;, 480, 50))
    if &quot;fillerTexto&quot; != save.DummyList[2]:
        if &quot;m&quot; == save.DummyList[2]:
            if &quot;JungleGAME&quot; != getCurrentSceneName():
                t = GameModel.get().scenes[48].getID()
                <s>if null ==</s>r = <b>0</b>
                temp = <s>e =</s>0<s>:</s>
                e = 0
                if null == temp:
                    temp = 0
                if null == e:
                    e = 0
                s = createFadeOut(1, e &lt;&lt; 16 | temp &lt;&lt; 8 | r)
                <s>if null ==</s>r = <b>0</b>
                temp = <s>e =</s>0<s>:</s>
                e = 0
                if null == temp:
                    temp = 0
… 16 unchanged lines
                s = save.OtherPlayers
                DropSomething(&quot;EquipmentPendant18&quot;, 1, 0, 0, 0, 0, 0, t, randomInt(0, floor(s[UserInfo_entry].ActorEvents_20._PlayerNode)))
        elif &quot;Die_Noob&quot; == save.DummyList[2]:
            <i>save.PlayerHP</i> = 0
        elif save.DummyList[2] == &quot;Ban_&quot; + save.UserInfo[0]:
            FirebaseStorage.cleanMarkedFiles(true)
            save.OptionsListAccount[26] = 4
            t = GameModel.get().scenes[15].getID()
            <s>if null ==</s>r = <b>0</b>
            temp = <s>e =</s>0<s>:</s>
            e = 0
            if null == temp:
                temp = 0
            if null == e:
                e = 0
            s = createFadeOut(1, e &lt;&lt; 16 | temp &lt;&lt; 8 | r)
            <s>if null ==</s>r = <b>0</b>
            temp = <s>e =</s>0<s>:</s>
            e = 0
            if null == temp:
                temp = 0
… 5 unchanged lines
            )
        elif save.DummyList[2] == &quot;Kick_&quot; + save.UserInfo[0]:
            t = GameModel.get().scenes[15].getID()
            <s>if null ==</s>r = <b>0</b>
            temp = <s>e =</s>0<s>:</s>
            e = 0
            if null == temp:
                temp = 0
            if null == e:
                e = 0
            s = createFadeOut(1, e &lt;&lt; 16 | temp &lt;&lt; 8 | r)
            <s>if null ==</s>r = <b>0</b>
            temp = <s>e =</s>0<s>:</s>
            e = 0
            if null == temp:
                temp = 0
… 22 unchanged lines
</pre>

</details>

### `AddNewPlayer`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>save.DummyText</i> = str(save.DummyList[1])
if save.DummyText != save.UserInfo[0]:
    s = save.OtherPlayers
    temp = str(save.DummyList[1])
    if temp not in save.OtherPlayers:
        <i>save.dummyMonsterNODE</i> = save.DummyList[2].moveData.destinationNode
        if not (save.dummyMonsterNODE &gt;= 0
            and save.dummyMonsterNODE &lt;= round(len(save.NodeNeighbors) - 1)):
            <i>save.dummyMonsterNODE</i> = 0
        s = save.PlayerMoveMaps[2]
        temp = save.DummyText
        s[temp] = save.dummyMonsterNODE
… 4 unchanged lines
        createRecycledActor(
            getActorType(20),
            max(
                <i>save.NodeX[floor(save.dummyMonsterNODE)]</i>,
                min(
                    -47
                    + save.DummyList[2].moveData.destinationX,
                    <i>save.NodeLength[floor(save.dummyMonsterNODE</i>)<i>]</i>
                )
            <b>),</b>
            <b>save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1</b>
        <b>)</b>
        getLastCreatedActor().ActorEvents_20._MouseClickX = max(
            <i>save.NodeX[floor(save.dummyMonsterNODE)]</i>,
            min(
                save.DummyList[2].moveData.destinationX,
                <i>save.NodeLength[floor(save.dummyMonsterNODE)]</i>
            )
        )
        s = save.OtherPlayers
        temp = save.DummyText
        s[temp] = getLastCreatedActor()
        createRecycledActor(
            getActorType(31),
            max(
                <i>save.NodeX[floor(save.dummyMonsterNODE)]</i>,
                min(
                    -47
                    + save.DummyList[2].moveData.destinationX,
                    <i>save.NodeLength[floor(save.dummyMonsterNODE)]</i>
                )
            ),
            <i>save.NodeY[floor(save.dummyMonsterNODE)]</i> - 49, 1
        )
        createRecycledActor(
            getActorType(24),
            max(
                <i>save.NodeX[floor(save.dummyMonsterNODE)]</i>,
                min(
                    -47
                    + save.DummyList[2].moveData.destinationX,
                    <i>save.NodeLength[floor(save.dummyMonsterNODE)]</i>
                )
            ),
            <i>save.NodeY[floor(save.dummyMonsterNODE)]</i> - 49, 1
        )
return 1
</pre>

</details>

### `CardChanceDaily`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.CCdal3DN = 0
if null != save.AFKtarget<i>:</i>
    s = CustomMaps.MonsterDrops
    <i>if</i> save.AFKtarget <s>, temp</s>in <i>CustomMaps.MonsterDrops</i>:
        e = 0
        s = CustomMaps.MonsterDrops
        t = s[save.AFKtarget]
        while e &lt; len(t):
            s = t[e]
            e += 1
            if &quot;Cards&quot; in str(s[0]):
                cache.DNSM.CCdal3DN = s[1]
                break
return cache.DNSM.CCdal3DN
</pre>

</details>

### `ChangeExistingPlayer`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if save.DummyList[1] != save.UserInfo[0]<i>:</i>
    s = save.OtherPlayers
    <s>,</s>temp = str(save.DummyList[1])
    <i>if</i> temp in <i>save.OtherPlayers:</i>
        <i>save.dummyMonsterNODE</i> = save.DummyList[2].moveData.destinationNode
        <i>if not (</i>save.dummyMonsterNODE &gt;= 0
            and save.dummyMonsterNODE &lt;= round(len(save.NodeNeighbors) - 1)<i>):</i>
            <i>save.dummyMonsterNODE</i> = 0
        <s>,</s>s = save.DummyList[2]
        <s>,</s>if &quot;moveData&quot; in <i>save.DummyList[2]:</i>
            s = save.DummyList[2].moveData
            <s>,</s>t = &quot;destinationNode&quot; in <i>save.DummyList[2].moveData</i>
        else<b>:</b>
            t = false
        <i>if</i> t<i>:</i>
            s = save.PlayerMoveMaps[2]
            <s>,</s>temp = str(save.DummyList[1])
            <s>, r = save.dummyMonsterNODE,</s>s[temp] = <i>save.dummyMonsterNODE</i>
        s = save.DummyList[2]
        <s>,</s>if &quot;moveData&quot; in <i>save.DummyList[2]:</i>
            s = save.DummyList[2].moveData
            <s>,</s>t = &quot;destinationX&quot; in <i>save.DummyList[2].moveData</i>
        else<b>:</b>
            t = false
        <i>if</i> t<i>:</i>
            s = save.OtherPlayers
            <i>t</i> = <b>s[</b>str(save.DummyList[1])<s>, t = s[temp</s>]
            <s>,</s>s = save.NodeX[floor(save.dummyMonsterNODE)]
            <b>t.ActorEvents_20._MouseClickX = max(</b>
                <b>s</b>,
                <s>temp =</s>min(
                    save.DummyList[2].moveData.destinationX,
                    save.NodeLength[floor(save.dummyMonsterNODE)]
                )
            <s>, t.ActorEvents_20._MouseClickX = max(s, temp</s>)
        <s>,</s>s = save.DummyList[2]
        <i>if</i> &quot;displayData&quot; in <i>save.DummyList[2]</i>:
            s = save.DummyList[2].displayData
            if &quot;PlayerEquipmentOrder&quot; in save.DummyList[2].displayData
                and save.DummyList[1] != save.UserInfo[0]:
… 7 unchanged lines
                save.DummyList[2].displayData.PlayerEquipmentOrder[2].push(&quot;Blank&quot;)
                save.DummyList[2].displayData.PlayerEquipmentOrder[2].push(&quot;Blank&quot;)
                for index in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder)):
                    <i>save.DummyNumber</i> = index
                    for index2 in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)])):
                        s = save.ItemDefinitionsGET
                        if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2]) in save.ItemDefinitionsGET:
… 39 unchanged lines
</pre>

</details>

### `MakeNewPlayerMap`

- **Retuned** `Engine.engine.gameAttributes.OtherPlayers  ->  save.OtherPlayers`

<details><summary>the whole rule</summary>

<pre>
<i>save.OtherPlayers</i> = new StringMap()
return 1
</pre>

</details>

### `RemoveExistingPlayer`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
DummyList_entry = str(save.DummyList[1])
if save.DummyList[1] != save.UserInfo[0]<i>:</i>
    s = save.OtherPlayers
    <s>,</s>temp = DummyList_entry
    <i>if</i> temp in <i>save.OtherPlayers</i>:
        s = save.OtherPlayers
        if null != s[DummyList_entry].ActorEvents_20._HelmetActor:
            s = save.OtherPlayers
            recycleActor(s[DummyList_entry].ActorEvents_20._HelmetActor)
        s = save.OtherPlayers
        if null != s[DummyList_entry].ActorEvents_20._WeaponActor:
            s = save.OtherPlayers
            recycleActor(s[DummyList_entry].ActorEvents_20._WeaponActor)
        s = save.OtherPlayers
        if null != s[DummyList_entry].ActorEvents_20._CapeActor:
            s = save.OtherPlayers
            recycleActor(s[DummyList_entry].ActorEvents_20._CapeActor)
        s = save.OtherPlayers
        if null != s[DummyList_entry].ActorEvents_20._ShirtActor:
            s = save.OtherPlayers
            recycleActor(s[DummyList_entry].ActorEvents_20._ShirtActor)
        s = save.OtherPlayers
        if null != s[DummyList_entry].ActorEvents_20._PetActor:
            s = save.OtherPlayers
            recycleActor(s[DummyList_entry].ActorEvents_20._PetActor)
        s = save.OtherPlayers
        recycleActor(s[DummyList_entry])
        s = save.OtherPlayers
        temp = DummyList_entry
        if temp in save.OtherPlayers:
            deletes[temp]
        for index in range(len(save.PlayerMoveMaps)):
            s = save.PlayerMoveMaps[index]
            temp = DummyList_entry
            if temp in save.PlayerMoveMaps[index]:
                temp = DummyList_entry
                s = save.PlayerMoveMaps[index]
                if temp in save.PlayerMoveMaps[index]:
                    deletes[temp]
return 1
</pre>

</details>
