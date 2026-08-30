# performETCaction

1.20b → 1.20c. *1 changed.*

### `DisableAutoMove`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (save.PlayerAutoMoveTOGGLE == 1):
+ if save.PlayerAutoMoveTOGGLE == 1:
+     t = save.PlayerMoveMaps[0]
      i = str(save.UserInfo[0])
-     if save.PlayerMoveMaps[0][i] != 3:
-         if save.PlayerMoveMaps[0][str(save.UserInfo[0])] != 4:
-             e = save.PlayerMoveMaps[0][str(save.UserInfo[0])] != 6
+     if t[i] != 3:
+         t = save.PlayerMoveMaps[0]
+         if t[str(save.UserInfo[0])] != 4:
+             t = save.PlayerMoveMaps[0]
+             e = t[str(save.UserInfo[0])] != 6
          else:
              e = false
      else:
          e = false
      if e:
-         removeImage(n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._UIinventory[332])
-         n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._UIinventory[332] = addImgInst("UIbuttons7.png")
+         removeImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[332])
+         save.PixelHelperActor[0].ActorEvents_29._UIinventory[332] = addImgInst("UIbuttons7.png")
          attachImageToActor(
-             n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._UIinventory[332],
+             save.PixelHelperActor[0].ActorEvents_29._UIinventory[332],
              save.PixelHelperActor[0], 413, 480, 1
          )
+         t = save.OtherPlayers
+         e = t[str(save.UserInfo[0])]
+         t = save.OtherPlayers
+         e.ActorEvents_20._MouseClickX = t[str(save.UserInfo[0])].getXCenter()
+         t = save.OtherPlayers
+         e = t[str(save.UserInfo[0])].getXCenter() - 18
+         save.PixelHelperActor[11].ActorEvents_112._Xcoord = round(e)
+         t = save.PlayerMoveMaps[0]
+         t[str(save.UserInfo[0])] = 1
+         t = save.PlayerMoveMaps[2]
          i = str(save.UserInfo[0])
-         i = str(save.UserInfo[0])
-         n.__cast(save.OtherPlayers[i].behaviors.getBehavior("ActorEvents_20"), z)._MouseClickX = save.OtherPlayers[i].getXCenter()
-         e = save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 18
-         n.__cast(save.PixelHelperActor[11].behaviors.getBehavior("ActorEvents_112"), fb)._Xcoord = round(e)
-         save.PlayerMoveMaps[0][str(save.UserInfo[0])] = 1
-         i = str(save.UserInfo[0])
-         _ = str(save.UserInfo[0])
-         save.PlayerMoveMaps[2][i] = n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode
+         temp = str(save.UserInfo[0])
+         t[i] = save.OtherPlayers[temp].ActorEvents_20._PlayerNode
          Engine.engine.gameAttributes.PlayerAutoMoveTOGGLE = 0
-         if n.__cast(save.PixelHelperActor[1].behaviors.getBehavior("ActorEvents_116"), Da)._GeneralINFO[4] == 0:
-             n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy = null
+         if save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] == 0:
+             t = save.OtherPlayers
+             t[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy = null
```
