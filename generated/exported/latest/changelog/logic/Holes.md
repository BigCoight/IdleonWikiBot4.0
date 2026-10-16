# Holes

1.22 → 1.23. *2 changed.*

### `VillagerExpPerHour`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
… 31 unchanged lines
    * save.Holes[3][floor(t)]
    * (1 + save.Holes[23][floor(t)])
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 51, 0) / 100)
    * (1 + ArcadeBonus(38 = <i>}x</i> Villager XP multi) / 100)
    * (1 + Summoning(&quot;GrimoireUpgBonus&quot;, 29, 0) / 100)
    * (1 + ArcaneType(&quot;ArcaneUpgBonus&quot;, 32, 0) / 100)
    * (
… 22 unchanged lines
</pre>

</details>

### `createOpal`

- **Retuned** `Engine.engine.gameAttributes.PopupType  ->  save.PopupType`
- **Retuned** `Engine.engine.gameAttributes.DummyText2  ->  save.DummyText2`
- **Retuned** `Engine.engine.gameAttributes.DummyNumber2  ->  save.DummyNumber2`

<details><summary>the whole rule</summary>

<pre>
save.PixelHelperActor[25].ActorEvents_670._TRIGGEREDtext = &quot;d&quot;
save.PixelHelperActor[25].shout(&quot;_customEvent_CavernStuffz&quot;)
<i>save.PopupType</i> = 0
<i>save.DummyText2</i> = &quot;OpalFound&quot;
<i>save.DummyNumber2</i> = 0
createRecycledActor(
    getActorType(262), t, i, 0
)
return 0
</pre>

</details>
