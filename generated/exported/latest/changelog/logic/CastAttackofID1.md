# CastAttackofID1

1.25 → 1.26. *1 changed.*

### `CastAttackofID1`

- **Added** a branch for `"SewerD" not in getCurrentSceneName() and "GrasslandsH" not in getCurrentSceneName() and "uAquaA6" not in getCurrentSceneName() and "Rift" not in getCurrentSceneName() and "wLavaAhole" not in getCurrentSceneName() and "Colosseum" not in getCurrentSceneName() and "zDesertMummy" not in getCurrentSceneName() and "boss" not in getCurrentSceneName().toLowerCase() and "BOSS" not in getCurrentSceneName() and "Town" not in getCurrentSceneName() and "Dungeon" not in getCurrentSceneName() and "ySnowD3" not in getCurrentSceneName() and save.NONdummies[46] == 0 and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1`: `temp = save.MonsterDefinitionsGET; "Monster" == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type`, in the branch for `e == 423`
  <br>`temp = save.MonsterDefinitionsGET; "Monster" == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type`
- **Removed** a branch for `"SewerD" not in getCurrentSceneName() and "uAquaA6" not in getCurrentSceneName() and "Rift" not in getCurrentSceneName() and "wLavaAhole" not in getCurrentSceneName() and "Colosseum" not in getCurrentSceneName() and "zDesertMummy" not in getCurrentSceneName() and "boss" not in getCurrentSceneName().toLowerCase() and "BOSS" not in getCurrentSceneName() and "Town" not in getCurrentSceneName() and "Dungeon" not in getCurrentSceneName() and "ySnowD3" not in getCurrentSceneName() and save.NONdummies[46] == 0 and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1`: `temp = save.MonsterDefinitionsGET; "Monster" == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type`, in the branch for `e == 423`
  <br>`temp = save.MonsterDefinitionsGET; "Monster" == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type`

<details><summary>the whole rule</summary>

<pre>
… 1031 unchanged lines
    save.MenuType2 = 76
elif e == 423:
    if &quot;SewerD&quot; not in getCurrentSceneName()
        <b>and &quot;GrasslandsH&quot; not in getCurrentSceneName()</b>
        and &quot;uAquaA6&quot; not in getCurrentSceneName()
        and &quot;Rift&quot; not in getCurrentSceneName()
        and &quot;wLavaAhole&quot; not in getCurrentSceneName()
… 32 unchanged lines
</pre>

</details>
