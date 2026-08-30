# DungAction

1.20b → 1.20c. *1 changed.*

### `ChopTree`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t == 0):
-     if (i >= 14):
-         if (randomInt(1, 1) == 1):
-             i = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
-             s = save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
-             s += 45
-                 * (
-                     2
-                     * n.__cast(
-                         save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                     )._PlayerDirection - 1
-                 )
+ if t == 0:
+     if i >= 14:
+         if randomInt(1, 1) == 1:
+             e = save.OtherPlayers
+             i = e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             e = save.OtherPlayers
+             s = e[str(save.UserInfo[0])].getXCenter() - 16
+             e = save.OtherPlayers
+             s += 45 * (2 * e[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection - 1)
+             e = save.OtherPlayers
              DropSomething(
                  "PalmTreeD", 1, 0, 0, 0, i, 0, s,
-                 n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
              )
      else:
          Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
… 5 unchanged lines
          )
          Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
  elif t == 1:
-     if n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] > -0.5:
-         if n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] == 3:
+     if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] > -0.5:
+         if save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 3:
              cache.DNSM.DungActDN = 26
              cache.DNSM.DungActDN2 = "void_imperium"
              cache.DNSM.DungActDN3 = "frogY"
-         elif n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] == 2:
+         elif save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 2:
              cache.DNSM.DungActDN = 18
              cache.DNSM.DungActDN2 = "plat"
              cache.DNSM.DungActDN3 = "frogBIG"
-         elif n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._DungINFO[0] == 1:
+         elif save.PixelHelperActor[9].ActorEvents_498._DungINFO[0] == 1:
              cache.DNSM.DungActDN = 10
              cache.DNSM.DungActDN2 = "iron"
              cache.DNSM.DungActDN3 = "frogP"
… 3 unchanged lines
              cache.DNSM.DungActDN3 = "frogG"
          if i >= cache.DNSM.DungActDN
              or i == 9999:
-             randomInt(1, ceil(1 + DungeonStat("PartySize") / 1.5)) != 1 and i != 9999 or (if i < 1000:
+             if not (randomInt(1, ceil(1 + DungeonStat("PartySize") / 1.5)) != 1
+                 and i != 9999):
+                 if i < 1000:
                      FirebaseStorage.partyOther("Dungeon1fg", 0, 0, 0)
                  CreateMonster(
                      str(cache.DNSM.DungActDN3), 6, 10
                  )
                  if "frogBIG" == cache.DNSM.DungActDN3:
-                 getLastCreatedActor().setFilter([createHueFilter(90)]))
+                     getLastCreatedActor().setFilter([createHueFilter(90)])
          else:
              Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
              Engine.engine.gameAttributes.dummyDamageDealt = 0
… 7 unchanged lines
  elif t == 2:
      if i >= 17:
          if 0.8 + (i - 17) / 50 > randomFloat():
-             i = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
-             s = save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
-             s += 45
-                 * (
-                     2
-                     * n.__cast(
-                         save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                     )._PlayerDirection - 1
-                 )
+             e = save.OtherPlayers
+             i = e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             e = save.OtherPlayers
+             s = e[str(save.UserInfo[0])].getXCenter() - 16
+             e = save.OtherPlayers
+             s += 45 * (2 * e[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection - 1)
+             e = save.OtherPlayers
              DropSomething(
                  "Tree7D", 1, 0, 0, 0, i, 0, s,
-                 n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
              )
      else:
          Engine.engine.gameAttributes.DummyText = "etcPixelDropLol"
… 7 unchanged lines
```
