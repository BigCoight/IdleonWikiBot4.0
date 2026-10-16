# ActionBlock

1.22 → 1.23. *9 changed.*

### `AutoUseAllEggies`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
for index in range(100):
    if save.Breeding[0][0] == 0:
        break
    save.Breeding[3][8] += Breeding(&quot;GeneticsPerTrashPet&quot;, &quot;0&quot;, 0, 0)
    steamachieve(59, 1)
    ActionBlock(&quot;GiveBreedEXP&quot;, &quot;0&quot;, 0, 0)
    I = 0
    while I &lt; len(save.Breeding[0]):
        <b>F = I</b>
        <b>I += 1</b>
        if <s>f =</s>F <s>++</s>+ 1 == len(save.Breeding[0]):
            save.Breeding[0][F] = 0
        else:
            save.Breeding[0][F] = save.Breeding[0][F + 1]
</pre>

</details>

### `GiveAllEZaccessFR`

- **Retuned** `Engine.engine.gameAttributes.DummyNumber  ->  save.DummyNumber, in 3 places`
- **Added** `keys(save.PlayerDATABASE) d =`
- **Removed** `= keys(save.PlayerDATABASE)`
- **Removed** `r = Engine.engine r.gameAttributes.DummyNumber =, in 3 places`
- **Added** `=, in 3 places`

<details><summary>the whole rule</summary>

<pre>
if save.AchieveReg[34 = Platinum 200G] == -1:
    <i>save.DummyNumber</i> = 0
    <s>d = len(</s>g = keys(save.PlayerDATABASE)
    <b>d = len(g</b>)
    b = 0
    while b &lt; d:
        N = g[b++]
        if save.PlayerDATABASE[str(N)].NPCdialogue.Dog_Bone &gt; 5:
            <s>r = Engine.engine</s>
            <s>r.gameAttributes.DummyNumber =</s>save.DummyNumber +<b>=</b> 1
    if save.DummyNumber &gt; 0
        and save.OptionsListAccount[16] &gt; 0:
        for index in range(floor(min(save.OptionsListAccount[16], 3))):
            save.CurrenciesOwned.KeysAll[0] += save.DummyNumber
        save.OptionsListAccount[16] = 0
if save.AchieveReg[118 = Skill Master] == -1:
    <i>save.DummyNumber</i> = 0
    <s>d = len(</s>g = keys(save.PlayerDATABASE)
    <b>d = len(g</b>)
    b = 0
    while b &lt; d:
        N = g[b++]
        if save.PlayerDATABASE[str(N)].NPCdialogue.Djonnut &gt; 5:
            <s>r = Engine.engine</s>
            <s>r.gameAttributes.DummyNumber =</s>save.DummyNumber +<b>=</b> 1
    if save.DummyNumber &gt; 0
        and save.OptionsListAccount[31] &gt; 0:
        for index2 in range(floor(min(save.OptionsListAccount[31], 3))):
            save.CurrenciesOwned.KeysAll[1] += save.DummyNumber
        save.OptionsListAccount[31] = 0
if save.AchieveReg[173 = Top Cogs] == -1:
    <i>save.DummyNumber</i> = 0
    <s>d = len(</s>g = keys(save.PlayerDATABASE)
    <b>d = len(g</b>)
    b = 0
    while b &lt; d:
        N = g[b++]
        if save.PlayerDATABASE[str(N)].NPCdialogue.Bellows &gt; 8.5:
            <s>r = Engine.engine</s>
            <s>r.gameAttributes.DummyNumber =</s>save.DummyNumber +<b>=</b> 1
    if save.DummyNumber &gt; 0
        and save.OptionsListAccount[80] &gt; 0:
        for index3 in range(floor(min(save.OptionsListAccount[80], 3))):
… 17 unchanged lines
</pre>

</details>

### `GiveIdleSkillingReward`

- **Retuned** `Engine.engine.gameAttributes.DummyText3  ->  save.DummyText3, in 4 places`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber  ->  save.DummyNumber, in 4 places`
- **Retuned** `Engine.engine.gameAttributes.DummyText  ->  save.DummyText, in 5 places`

<details><summary>the whole rule</summary>

<pre>
… 90 unchanged lines
                    elif index3 == 8:
                        save.OptionsListAccount[74] += 750
                        save.OptionsListAccount[121] = 14
                        <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
                        <i>save.DummyNumber</i> = 10
                        <i>save.DummyText</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;Nice_job_&quot; + save.UserInfo[0] + &quot;,_I_deposited_the_750_balls_to_your_arcade!&quot;, getScreenX() + 400, getScreenY() + 25))
                    elif index3 == 9:
                        DropSomething(
                            &quot;Trophy16&quot;, 1, 0, 2, 3, Et[Ut].ActorEvents_20._PlayerNode, 0,
                            (xt[Pt].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                elif index3 &gt; save.OptionsListAccount[120]:
                    <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
                    <i>save.DummyNumber</i> = 10
                    <i>save.DummyText</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;Woah_there_&quot; + save.UserInfo[0] + &quot;,_you_gotta_claim_the_rewards_in_order!&quot;, getScreenX() + 400, getScreenY() + 25))
                else:
                    <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
                    <i>save.DummyNumber</i> = 10
                    <i>save.DummyText</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;You_already_claimed_that_reward!_If_you_want_more_free_stuff,_you&#x27;re_gonna_have_to_come_back_with_a_different_code!&quot;, getScreenX() + 400, getScreenY() + 25))
                break
            <i>save.DummyText3</i> = &quot;KillDialogueEarly&quot;
            <i>save.DummyNumber</i> = 10
            if save.OptionsListAccount[121] &lt; 2:
                <i>save.DummyText</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;Yo_yo_hold_up_&quot; + save.UserInfo[0] + &quot;!_Sorry_to_slow_you_down,_but_I&#x27;m_gonna_need_you_to_wait_until_tomorrow_before_you_claim_the_next_reward!&quot;, getScreenX() + 400, getScreenY() + 25))
            else:
                <i>save.DummyText</i> = str(DialogueETC(&quot;Lava_Flame2&quot;, &quot;Yo_yo_hold_up_&quot; + save.UserInfo[0] + &quot;!_Sorry_to_slow_you_down,_but_I&#x27;m_gonna_need_you_to_wait_another_&quot; + save.OptionsListAccount[121] + &quot;_days_before_you_claim_more_rewards!&quot;, getScreenX() + 400, getScreenY() + 25))
</pre>

</details>

### `InitItemDefinitions`

- **Retuned** `r = Engine.engine r.gameAttributes.DummyMap  ->  save.DummyMap, in 4 places`
- **Retuned** `r.gameAttributes.DummyMap  ->  save.DummyMap, in 4 places`
- **Added** `keys(save.DummyMap) d =`
- **Removed** `= keys(save.DummyMap)`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyMap</i> = FirebaseStorage.deepCopyMap(ItemDefinitions4.get())
g = keys(save.DummyMap)
d = len(g)
b = 0
while b &lt; d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
<b>save.DummyMap = new StringMap()</b>
r = Engine.engine
<i>save.DummyMap</i> = FirebaseStorage.deepCopyMap(ItemDefinitions5.get())
<s>d = len(</s>g = keys(save.DummyMap)
<b>d = len(g</b>)
b = 0
while b &lt; d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
<b>save.DummyMap = new StringMap()</b>
r = Engine.engine
<i>save.DummyMap</i> = FirebaseStorage.deepCopyMap(ItemDefinitions6.get())
<s>d = len(</s>g = keys(save.DummyMap)
<b>d = len(g</b>)
b = 0
while b &lt; d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
<i>save.DummyMap</i> = new StringMap()
</pre>

</details>

### `MakeOutpost_RG`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if len(save.RoyalMaps[floor(i)]) &lt; 3<i>:</i>
    <i>if</i> i == 2
        and save.RoyalG[3][3] == 2<i>:</i>
        save.RoyalG[3][3] = 3
    <i>save.DummyList2</i> = []
    <s>, r = Engine.engine.gameAttributes.DummyList2 = temp,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(-1)
    <s>,</s>save.DummyList2.push(-1)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.DummyList2.push(211111111)
    <s>,</s>save.DummyList2.push(0)
    <s>,</s>save.RoyalMaps[floor(i)] = save.DummyList2
    <i>save.DummyList2</i> = []
    <s>, r = Engine.engine.gameAttributes.DummyList2 = temp,</s>R = cache.DNSM
    <i>if cache.DNSM.TotKngdSt is set:</i>
        R = cache.DNSM.TotKngdSt
        <i>if cache.DNSM.TotKngdSt[</i>&quot;4&quot;<i>] is set</i>:
            if cache.DNSM.TotKngdSt[&quot;4&quot;] is set:
                deleter[&quot;4&quot;]
</pre>

</details>

### `ReSync_Skill_Type_N1`

- **Retuned** `Engine.engine.gameAttributes.DummyNumber3  ->  save.DummyNumber3, in 3 places`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber4  ->  save.DummyNumber4, in 3 places`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber5  ->  save.DummyNumber5`
- **Added** `keys(save.PlayerDATABASE) d =`
- **Removed** `= keys(save.PlayerDATABASE)`
- **Retuned** `r = Engine.engine r.gameAttributes.DummyNumber3  ->  save.DummyNumber3, in 3 places`
- **Retuned** `Wt = Engine.engine Wt.gameAttributes.DummyNumber3  ->  save.DummyNumber3, in 3 places`
- **Retuned** `r = Engine.engine r.gameAttributes.DummyNumber4  ->  save.DummyNumber4, in 3 places`
- **Retuned** `Wt = Engine.engine Wt.gameAttributes.DummyNumber4  ->  save.DummyNumber4, in 3 places`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyNumber3</i> = 1
<i>save.DummyNumber4</i> = 0
<i>save.DummyNumber5</i> = i
<s>d = len(</s>g = keys(save.PlayerDATABASE)
<b>d = len(g</b>)
b = 0
while b &lt; d:
    N = g[b++]
    if save.UserInfo[0] != N:
        if save.PlayerDATABASE[str(N)].Lv0[floor(save.DummyNumber5)] &gt; save.DummyNumber3:
            <i>save.DummyNumber3</i> = save.PlayerDATABASE[str(N)].Lv0[floor(save.DummyNumber5)]
    elif save.Lv0[floor(save.DummyNumber5)] &gt; save.DummyNumber3:
        <i>save.DummyNumber3</i> = save.Lv0[floor(save.DummyNumber5)]
<s>d = len(</s>g = keys(save.PlayerDATABASE)
<b>d = len(g</b>)
b = 0
while b &lt; d:
    N = g[b++]
    if save.UserInfo[0] != N:
        if save.PlayerDATABASE[str(N)].Lv0[floor(save.DummyNumber5)] == save.DummyNumber3
            and save.PlayerDATABASE[str(N)].Exp0[floor(save.DummyNumber5)] &gt; save.DummyNumber4:
            <i>save.DummyNumber4</i> = save.PlayerDATABASE[str(N)].Exp0[floor(save.DummyNumber5)]
    elif save.Lv0[floor(save.DummyNumber5)] == save.DummyNumber3
        and save.Exp0[floor(save.DummyNumber5)] &gt; save.DummyNumber4:
        <i>save.DummyNumber4</i> = save.Exp0[floor(save.DummyNumber5)]
if save.DummyNumber3 &gt; save.Lv0[floor(save.DummyNumber5)]:
    save.Lv0[floor(save.DummyNumber5)] = save.DummyNumber3
    IncreaseExpREQ(save.DummyNumber5)
save.Exp0[floor(save.DummyNumber5)] = save.DummyNumber4
</pre>

</details>

### `SwapPremStats`

- **Removed** `createRecycledActor_value = createRecycledActor(getActorType(38), getMouseX() - randomInt(-20, 20), getMouseY() - randomInt(-25, 5), 0)`
- **Retuned** `Engine.engine.gameAttributes.DummyPixelType  ->  save.DummyPixelType`
- **Retuned** `r = Engine.engine r.gameAttributes.DummyNumber  ->  save.DummyNumber, in 5 places`
- **Retuned** `createRecycledActor_value Engine.engine.gameAttributes.DummyPixelType  ->  createRecycledActor(getActorType(38), getMouseX() - randomInt(-20, 20), getMouseY() - randomInt(-25, 5), 0) save.DummyPixelType`
- **Retuned** `createRecycledActor_value  ->  createRecycledActor(getActorType(38), getMouseX() - randomInt(-20, 20), getMouseY() - randomInt(-25, 5), 0)`

<details><summary>the whole rule</summary>

<pre>
… 4 unchanged lines
    and &quot;StonePremStatswap&quot; == str(save.InventoryOrder[floor(i)])
    and (R = save.ItemDefinitionsGET, y = str(save.InventoryOrder[floor(i - 1)]), &quot;PREMIUM_HELMET&quot; == R[y].Type or save.ItemMap[floor(i - 1)].Premiumified == 1)
    and (R = save.ItemDefinitionsGET, y = str(save.InventoryOrder[floor(i + 1)]), &quot;PREMIUM_HELMET&quot; == R[y].Type or save.ItemMap[floor(i + 1)].Premiumified == 1):
    <s>createRecycledActor_value = createRecycledActor(</s>
        <s>getActorType(38),</s>
        <s>getMouseX() - randomInt(-20, 20),</s>
        <s>getMouseY() - randomInt(-25, 5), 0</s>
    <s>)</s>
    cache.DNSM.PremSwapUQtxt = &quot;0&quot;
    cache.DNSM.PremSwapUQval = 0
    R = save.ItemDefinitionsGET
… 59 unchanged lines
    R = save.ItemDefinitionsGET
    K = &quot;PREMIUM_HELMET&quot; != R[str(save.InventoryOrder[floor(i + 1)])].Type
        and cache.DNSM.PremSwapUQval == 0
    <i>save.DummyPixelType</i> = 10
    <i>save.DummyNumber</i> = randomInt(120, 140)
    <i>createRecycledActor(</i>
        <i>getActorType(38),</i>
        <i>getMouseX() - randomInt(-20, 20),</i>
        <i>getMouseY() - randomInt(-25, 5), 0</i>
    <i>)</i>
    <i>save.DummyPixelType</i> = 10
    <i>save.DummyNumber</i> = randomInt(120, 140)
    <i>createRecycledActor(</i>
        <i>getActorType(38),</i>
        <i>getMouseX() - randomInt(-20, 20),</i>
        <i>getMouseY() - randomInt(-25, 5), 0</i>
    <i>)</i>
    <i>save.DummyPixelType</i> = 10
    <i>save.DummyNumber</i> = randomInt(120, 140)
    <i>createRecycledActor(</i>
        <i>getActorType(38),</i>
        <i>getMouseX() - randomInt(-20, 20),</i>
        <i>getMouseY() - randomInt(-25, 5), 0</i>
    <i>)</i>
    <i>save.DummyPixelType</i> = 10
    <i>save.DummyNumber</i> = randomInt(120, 140)
    <i>createRecycledActor(</i>
        <i>getActorType(38),</i>
        <i>getMouseX() - randomInt(-20, 20),</i>
        <i>getMouseY() - randomInt(-25, 5), 0</i>
    <i>)</i>
    <i>save.DummyPixelType</i> = 10
    <i>save.DummyNumber</i> = randomInt(120, 140)
    <i>createRecycledActor(</i>
        <i>getActorType(38),</i>
        <i>getMouseX() - randomInt(-20, 20),</i>
        <i>getMouseY() - randomInt(-25, 5), 0</i>
    <i>)</i>
</pre>

</details>

### `WormholeMob`

- **Added** `= WormholeMob`

<details><summary>the whole rule</summary>

<pre>
save.PixelHelperActor[8].ActorEvents_481._GenINFO[84] += i
save.PixelHelperActor[8].ActorEvents_481._GenINFO[85] = t
if save.CurrentMap == 166:
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[85] = CustomLists.RiftStuff[2 <b>= WormholeMob</b>][floor(RiftStuff(&quot;Mob&quot;, 0))]
</pre>

</details>

### `anyBasicAttack`

- **Retuned** `Engine.engine.gameAttributes.PlayerMP  ->  save.PlayerMP`

<details><summary>the whole rule</summary>

<pre>
if Dungon() != -1:
    <i>save.PlayerMP</i> = min(
        PlayerMPmax(),
        save.PlayerMP
        + PlayerMPmax()
        * cache.DNSM.DungeonStats.atkManaRegen / 100
    )
</pre>

</details>
