# ArbitraryCode

1.26 → 1.27. *2 changed.*

### `MonsterCash`

- **Added** a constant, / 100
  <br>`/ 100`

<details><summary>the whole rule</summary>

<pre>
… 48 unchanged lines
    * (
        1
        + 0.5 * Breeding(&quot;PetArenaBonus&quot;, &quot;0&quot;, 5, 0)
        + Thingies(&quot;FriendBonusStatz&quot;, 5, 0) <b>/ 100</b>
        + Breeding(&quot;PetArenaBonus&quot;, &quot;0&quot;, 14, 0)
        + ArbitraryCode(&quot;StatueBonusGiven19&quot;) / 100
    )
… 47 unchanged lines
</pre>

</details>

### `RemoveExistingPlayer`

- **Retuned** `temp  ->  o, in 10 places`
- **Retuned** `deletes[temp]  ->  deleter[o]`

<details><summary>the whole rule</summary>

<pre>
DummyList_entry = str(save.DummyList[1])
if save.DummyList[1] != save.UserInfo[0]:
    r = save.OtherPlayers
    <i>o</i> = DummyList_entry
    if <i>o</i> in save.OtherPlayers:
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._HelmetActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._HelmetActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._WeaponActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._WeaponActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._CapeActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._CapeActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._ShirtActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._ShirtActor)
        r = save.OtherPlayers
        if null != r[DummyList_entry].ActorEvents_20._PetActor:
            r = save.OtherPlayers
            recycleActor(r[DummyList_entry].ActorEvents_20._PetActor)
        r = save.OtherPlayers
        recycleActor(r[DummyList_entry])
        r = save.OtherPlayers
        <i>o</i> = DummyList_entry
        if <i>o</i> in save.OtherPlayers:
            <i>deleter</i>[<i>o</i>]
        for index in range(len(save.PlayerMoveMaps)):
            r = save.PlayerMoveMaps[index]
            <i>o</i> = DummyList_entry
            if <i>o</i> in save.PlayerMoveMaps[index]:
                <i>o</i> = DummyList_entry
                r = save.PlayerMoveMaps[index]
                if <i>o</i> in save.PlayerMoveMaps[index]:
                    <i>deleter</i>[<i>o</i>]
return 1
</pre>

</details>
