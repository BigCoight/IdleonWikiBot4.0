# ArbitraryCode

1.20b → 1.20c. *11 changed.*

### `AddChatMessage`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Lava_Flame2" == save.DummyList[1]
-     and FirebaseStorage.getServerVarLoad("LavaHacks") == 1):
+ if "Lava_Flame2" == save.DummyList[1]
+     and FirebaseStorage.getServerVarLoad("LavaHacks") == 1:
      save.NONdummies[8] = 12
      save.UserInfo
      if save.OptionsListAccount[102] < 10:
-         if ("a" == save.DummyList[2]):
-             t = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
+         if "a" == save.DummyList[2]:
+             s = save.OtherPlayers
+             t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             s = save.OtherPlayers
              CreateMonster(
                  "babaMummy", t,
-                 save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                 s[str(save.UserInfo[0])].getXCenter() - 16
              )
              save.OptionsListAccount[102] += 1
-         elif ("b" == save.DummyList[2]):
-             t = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
+         elif "b" == save.DummyList[2]:
+             s = save.OtherPlayers
+             t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             s = save.OtherPlayers
              CreateMonster(
                  "babayaga", t,
-                 save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                 s[str(save.UserInfo[0])].getXCenter() - 16
              )
-         elif ("c" == save.DummyList[2]):
-             t = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
+         elif "c" == save.DummyList[2]:
+             s = save.OtherPlayers
+             t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             s = save.OtherPlayers
              CreateMonster(
                  "babaHour", t,
-                 save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                 s[str(save.UserInfo[0])].getXCenter() - 16
              )
              save.OptionsListAccount[102] += 1
-         elif ("d" == save.DummyList[2]):
+         elif "d" == save.DummyList[2]:
              e = 0
-             for (e < 3):
-                 e++
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+             while e < 3:
+                 e += 1
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 r = save.OtherPlayers
                  CreateMonster(
                      "Crystal0", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     r[str(save.UserInfo[0])].getXCenter() - 16
                  )
-                 s = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 t = save.OtherPlayers
                  CreateMonster(
                      "Crystal1", s,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     t[str(save.UserInfo[0])].getXCenter() - 16
                  )
-                 _ = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 t = save.OtherPlayers
+                 temp = t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 t = save.OtherPlayers
                  CreateMonster(
-                     "Crystal2", _,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     "Crystal2", temp,
+                     t[str(save.UserInfo[0])].getXCenter() - 16
                  )
              save.OptionsListAccount[102] += 1
-         elif ("e" == save.DummyList[2]):
-             t = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
+         elif "e" == save.DummyList[2]:
+             s = save.OtherPlayers
+             t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             s = save.OtherPlayers
              CreateMonster(
                  "poopBig", t,
-                 save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                 s[str(save.UserInfo[0])].getXCenter() - 16
              )
-         elif ("f" == save.DummyList[2]):
+         elif "f" == save.DummyList[2]:
              e = 0
-             for (e < 10):
-                 e++
+             while e < 10:
+                 e += 1
                  t = str(CustomLists.RANDOlist[5 = AddChatMessage][randomInt(0, len(CustomLists.RANDOlist[5 = AddChatMessage]) - 2)])
-                 s = n.__cast(s[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode
+                 s = save.OtherPlayers
+                 s = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 r = save.OtherPlayers
                  CreateMonster(
                      t, s,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     r[str(save.UserInfo[0])].getXCenter() - 16
                  )
-         elif ("g" == save.DummyList[2]):
+         elif "g" == save.DummyList[2]:
              e = 0
-             for (e < 25):
-                 e++
+             while e < 25:
+                 e += 1
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "PremiumGem", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
              save.OptionsListAccount[102] += 1
-         elif ("h" == save.DummyList[2]):
+         elif "h" == save.DummyList[2]:
              e = 0
-             for (e < 50):
-                 e++
+             while e < 50:
+                 e += 1
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "PremiumGem", 2, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
              save.OptionsListAccount[102] += 1
          elif "i" == save.DummyList[2]:
-             t = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
+             s = save.OtherPlayers
+             t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             s = save.OtherPlayers
              CreateMonster(
                  "mini3a", t,
-                 save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                 s[str(save.UserInfo[0])].getXCenter() - 16
              )
              save.OptionsListAccount[102] += 1
          elif "j" == save.DummyList[2]:
-             t = n.__cast(
-                 save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-             )._PlayerNode
+             s = save.OtherPlayers
+             t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+             s = save.OtherPlayers
              CreateMonster(
                  "mini4a", t,
-                 save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                 s[str(save.UserInfo[0])].getXCenter() - 16
              )
              save.OptionsListAccount[102] += 1
          elif "k" == save.DummyList[2]:
              save.OptionsListAccount[102] += 1
              if randomFloat() < 0.17:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "babaHour", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
              elif randomFloat() < 0.1:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "babaMummy", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
              elif randomFloat() < 0.11:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "mini4a", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
              elif randomFloat() < 0.23:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "poopBig", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
              elif randomFloat() < 0.2:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "mini3a", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
              elif randomFloat() < 0.35:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "babayaga", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
              else:
-                 t = n.__cast(
-                     save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z
-                 )._PlayerNode
+                 s = save.OtherPlayers
+                 t = s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
+                 s = save.OtherPlayers
                  CreateMonster(
                      "mushG", t,
-                     save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 16
+                     s[str(save.UserInfo[0])].getXCenter() - 16
                  )
          elif "l" == save.DummyList[2]:
              save.OptionsListAccount[102] += 1
              if save.TimeAway.GlobalTime % 200 == 1:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "Timecandy6", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
              elif save.TimeAway.GlobalTime % 200 < 10:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "Timecandy5", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
              elif save.TimeAway.GlobalTime % 200 < 30:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "Timecandy4", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
              elif save.TimeAway.GlobalTime % 200 < 75:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "Timecandy3", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
              else:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "Timecandy2", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
          elif "n" == save.DummyList[2]:
              save.OptionsListAccount[102] += 1
              save.Holes[11][64] = 0
              t = randomInt(0, 960)
+             s = save.OtherPlayers
              DropSomething(
                  "Quest71", 1, 0, 0, 0, 0, 0, t,
-                 randomInt(
-                     0,
-                     floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                 )
+                 randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
              )
              t = randomInt(0, 960)
+             s = save.OtherPlayers
              DropSomething(
                  "Quest71", 1, 0, 0, 0, 0, 0, t,
-                 randomInt(
-                     0,
-                     floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                 )
+                 randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
              )
              t = randomInt(0, 960)
+             s = save.OtherPlayers
              DropSomething(
                  "Quest71", 1, 0, 0, 0, 0, 0, t,
-                 randomInt(
-                     0,
-                     floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                 )
+                 randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
              )
              t = randomInt(0, 960)
+             s = save.OtherPlayers
              DropSomething(
                  "Quest71", 1, 0, 0, 0, 0, 0, t,
-                 randomInt(
-                     0,
-                     floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                 )
+                 randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
              )
          elif "p" == save.DummyList[2]:
              if save.OptionsListAccount[102] < 10:
… 20 unchanged lines
          if "m" == save.DummyList[2]:
              if "JungleGAME" != getCurrentSceneName():
                  t = GameModel.get().scenes[48].getID()
-                 if null == r = _ = e = 0:
+                 if null == r = temp = e = 0:
                      r = 0
+                 if null == temp:
+                     temp = 0
                  if null == e:
                      e = 0
-                 if null == e:
+                 s = createFadeOut(1, e << 16 | temp << 8 | r)
+                 if null == r = temp = e = 0:
                      r = 0
-                 s = createFadeOut(1, e << 16 | _ << 8 | r)
-                 if null == r = _ = e = 0:
-                     r = 0
-                 if null == _:
-                     _ = 0
+                 if null == temp:
+                     temp = 0
                  if null == e:
                      e = 0
                  switchScene(
                      t, s,
-                     createFadeIn(1, e << 16 | _ << 8 | r)
+                     createFadeIn(1, e << 16 | temp << 8 | r)
                  )
          elif "SteamC" == save.DummyList[2]:
              save.OptionsListAccount[102] += 1
              if FirebaseStorage.isElectron() == 1:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "Timecandy7", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
          elif "SteamP" == save.DummyList[2]:
              save.OptionsListAccount[102] += 1
              if FirebaseStorage.isElectron() == 1:
                  t = randomInt(0, 960)
+                 s = save.OtherPlayers
                  DropSomething(
                      "EquipmentPendant18", 1, 0, 0, 0, 0, 0, t,
-                     randomInt(
-                         0,
-                         floor(n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode)
-                     )
+                     randomInt(0, floor(s[str(save.UserInfo[0])].ActorEvents_20._PlayerNode))
                  )
          elif "Die_Noob" == save.DummyList[2]:
              Engine.engine.gameAttributes.PlayerHP = 0
… 1 unchanged lines
              FirebaseStorage.cleanMarkedFiles(true)
              save.OptionsListAccount[26] = 4
              t = GameModel.get().scenes[15].getID()
-             if null == r = _ = e = 0:
+             if null == r = temp = e = 0:
                  r = 0
+             if null == temp:
+                 temp = 0
              if null == e:
                  e = 0
-             if null == e:
+             s = createFadeOut(1, e << 16 | temp << 8 | r)
+             if null == r = temp = e = 0:
                  r = 0
-             s = createFadeOut(1, e << 16 | _ << 8 | r)
-             if null == r = _ = e = 0:
-                 r = 0
-             if null == _:
-                 _ = 0
+             if null == temp:
+                 temp = 0
              if null == e:
                  e = 0
              switchScene(
                  t, s,
-                 createFadeIn(1, e << 16 | _ << 8 | r)
+                 createFadeIn(1, e << 16 | temp << 8 | r)
              )
          elif save.DummyList[2] == "Kick_" + save.UserInfo[0]:
              t = GameModel.get().scenes[15].getID()
-             if null == r = _ = e = 0:
+             if null == r = temp = e = 0:
                  r = 0
+             if null == temp:
+                 temp = 0
              if null == e:
                  e = 0
-             if null == e:
+             s = createFadeOut(1, e << 16 | temp << 8 | r)
+             if null == r = temp = e = 0:
                  r = 0
-             s = createFadeOut(1, e << 16 | _ << 8 | r)
-             if null == r = _ = e = 0:
-                 r = 0
-             if null == _:
-                 _ = 0
+             if null == temp:
+                 temp = 0
              if null == e:
                  e = 0
              switchScene(
                  t, s,
-                 createFadeIn(1, e << 16 | _ << 8 | r)
+                 createFadeIn(1, e << 16 | temp << 8 | r)
              )
+ s = save.OtherPlayers
  if str(save.DummyList[1]) in save.OtherPlayers:
-     if n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ChatTextLAST != save.DummyList[2]:
-         n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ChatText = str(save.DummyList[2])
-         n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ChatTextLAST = str(save.DummyList[2])
+     s = save.OtherPlayers
+     if s[str(save.DummyList[1])].ActorEvents_20._ChatTextLAST != save.DummyList[2]:
+         s = save.OtherPlayers
+         t = s[str(save.DummyList[1])]
+         t.ActorEvents_20._ChatText = str(save.DummyList[2])
+         s = save.OtherPlayers
+         t = s[str(save.DummyList[1])]
+         t.ActorEvents_20._ChatTextLAST = str(save.DummyList[2])
          FriendsListREALz(
              "Map",
              str(save.DummyList[1]),
… 3 unchanged lines
```

### `AddNewPlayer`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  s = Engine.engine
  s.gameAttributes.DummyText = str(save.DummyList[1])
  if save.DummyText != save.UserInfo[0]:
-     str(save.DummyList[1]) in save.OtherPlayers or (save.OtherPlayers = Engine.engine
-     save.OtherPlayers.gameAttributes.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
-     save.dummyMonsterNODE >= 0 and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1) or Engine.engine.gameAttributes.dummyMonsterNODE = 0
-     save.PlayerMoveMaps[2][save.DummyText] = save.dummyMonsterNODE
-     save.PlayerMoveMaps[0][save.DummyText] = 1
-     save.PlayerMoveMaps[1][save.DummyText] = 0
+     s = save.OtherPlayers
+     temp = str(save.DummyList[1])
+     if temp not in save.OtherPlayers:
+         s = Engine.engine
+         s.gameAttributes.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
+         if not (save.dummyMonsterNODE >= 0
+             and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1)):
+             Engine.engine.gameAttributes.dummyMonsterNODE = 0
+         s = save.PlayerMoveMaps[2]
+         temp = save.DummyText
+         s[temp] = save.dummyMonsterNODE
+         s = save.PlayerMoveMaps[0]
+         s[save.DummyText] = 1
+         s = save.PlayerMoveMaps[1]
+         s[save.DummyText] = 0
          createRecycledActor(
              getActorType(20),
              max(
… 6 unchanged lines
              ),
              save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
          )
-     n.__cast(getLastCreatedActor().behaviors.getBehavior("ActorEvents_20"), z)._MouseClickX = max(save.NodeX[floor(save.dummyMonsterNODE)], min(save.DummyList[2].moveData.destinationX, save.NodeLength[floor(save.dummyMonsterNODE)]))
-     save.OtherPlayers[save.DummyText] = getLastCreatedActor()
+         getLastCreatedActor().ActorEvents_20._MouseClickX = max(
+             save.NodeX[floor(save.dummyMonsterNODE)],
+             min(
+                 save.DummyList[2].moveData.destinationX,
+                 save.NodeLength[floor(save.dummyMonsterNODE)]
+             )
+         )
+         s = save.OtherPlayers
+         temp = save.DummyText
+         s[temp] = getLastCreatedActor()
          createRecycledActor(
              getActorType(31),
              max(
… 6 unchanged lines
              ),
              save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
          )
-     createRecycledActor(getActorType(24), max(save.NodeX[floor(save.dummyMonsterNODE)], min(-47 + save.DummyList[2].moveData.destinationX, save.NodeLength[floor(save.dummyMonsterNODE)])), save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1))
+         createRecycledActor(
+             getActorType(24),
+             max(
+                 save.NodeX[floor(save.dummyMonsterNODE)],
+                 min(
+                     -47
+                     + save.DummyList[2].moveData.destinationX,
+                     save.NodeLength[floor(save.dummyMonsterNODE)]
+                 )
+             ),
+             save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
+         )
  return 1
```

### `CardChanceDaily`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.CCdal3DN = 0
- if null != save.AFKtarget and s = CustomMaps.MonsterDrops
- save.AFKtarget in s:
+ if null != save.AFKtarget
+     and s = CustomMaps.MonsterDrops, save.AFKtarget = save.AFKtarget, save.AFKtarget in s:
      e = 0
-     for (e < len(n.__cast(CustomMaps.MonsterDrops[save.AFKtarget], Array))):
-         s = n.__cast(s[save.AFKtarget], Array)[e]
-         ++e
+     s = CustomMaps.MonsterDrops
+     while e < len(s[save.AFKtarget]):
+         s = s[save.AFKtarget][e]
+         e += 1
          if "Cards" in str(s[0]):
              cache.DNSM.CCdal3DN = s[1]
              break
  return cache.DNSM.CCdal3DN
```

### `ChangeExistingPlayer`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (save.DummyList[1] != save.UserInfo[0] and (s = save.OtherPlayers
- _ = str(save.DummyList[1])
- if _ in s:
-     Engine.engine.gameAttributes.dummyMonsterNODE = save.DummyList[2].moveData.destinationNode
-     save.dummyMonsterNODE >= 0 and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1) or Engine.engine.gameAttributes.dummyMonsterNODE = 0
-     if "moveData" in save.DummyList[2]:
-         t = "destinationNode" in save.DummyList[2].moveData
-     else:
-         t = false
-     if t:
-         save.PlayerMoveMaps[2][str(save.DummyList[1])] = save.dummyMonsterNODE
-     if "moveData" in save.DummyList[2]:
-         t = "destinationX" in save.DummyList[2].moveData
-     else:
-         t = false
-     if t:
-         _ = str(save.DummyList[1])
-         _ = min(
-             save.DummyList[2].moveData.destinationX,
-             save.NodeLength[floor(save.dummyMonsterNODE)]
-         )
-         n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._MouseClickX = max(save.NodeX[floor(save.dummyMonsterNODE)], _)
-     "displayData" in save.DummyList[2])):
+ if save.DummyList[1] != save.UserInfo[0]
+     and (s = save.OtherPlayers, temp = str(save.DummyList[1]), temp in s and (s = Engine.engine, r = save.DummyList[2].moveData.destinationNode, s.gameAttributes.dummyMonsterNODE = r, save.dummyMonsterNODE >= 0 and save.dummyMonsterNODE <= round(len(save.NodeNeighbors) - 1) or Engine.engine.gameAttributes.dummyMonsterNODE = 0, s = save.DummyList[2], if "moveData" in s then s = save.DummyList[2].moveData, t = "destinationNode" in s else t = false, t and s = save.PlayerMoveMaps[2], temp = str(save.DummyList[1]), r = save.dummyMonsterNODE, s[temp] = r, s = save.DummyList[2], if "moveData" in s then s = save.DummyList[2].moveData, t = "destinationX" in s else t = false, t and s = save.OtherPlayers, temp = str(save.DummyList[1]), t = s[temp], s = save.NodeX[floor(save.dummyMonsterNODE)], temp = min(save.DummyList[2].moveData.destinationX, save.NodeLength[floor(save.dummyMonsterNODE)]), t.ActorEvents_20._MouseClickX = max(s, temp), s = save.DummyList[2], "displayData" in s)):
+     s = save.DummyList[2].displayData
      if "PlayerEquipmentOrder" in save.DummyList[2].displayData
          and save.DummyList[1] != save.UserInfo[0]:
          save.DummyList[2].displayData.PlayerEquipmentOrder[2] = []
… 5 unchanged lines
          save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
          save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
          save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
-         for i in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder)):
-             Engine.engine.gameAttributes.DummyNumber = i
-             for o in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)])):
-                 if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o]) in save.ItemDefinitionsGET:
+         for index in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder)):
+             Engine.engine.gameAttributes.DummyNumber = index
+             for index2 in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)])):
+                 s = save.ItemDefinitionsGET
+                 if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2]) in save.ItemDefinitionsGET:
                      if "Lava_Flame2" != save.DummyList[1]
-                         and save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o] in CustomLists.RANDOlist[64 = ChangeExistingPlayer]:
-                         save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o] = "Blank"
+                         and save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] in CustomLists.RANDOlist[64 = ChangeExistingPlayer]:
+                         save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] = "Blank"
                  else:
-                     save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][o] = "Blank"
-         n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._PlayerEquipmentOrder = save.DummyList[2].displayData.PlayerEquipmentOrder
+                     save.DummyList[2].displayData.PlayerEquipmentOrder[floor(save.DummyNumber)][index2] = "Blank"
+         s = save.OtherPlayers
+         t = s[str(save.DummyList[1])]
+         t.ActorEvents_20._PlayerEquipmentOrder = save.DummyList[2].displayData.PlayerEquipmentOrder
+     s = save.DummyList[2].displayData
      if "P0" in save.DummyList[2].displayData
          and save.DummyList[1] != save.UserInfo[0]:
-         n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[0] = save.DummyList[2].displayData.P0
+         s = save.OtherPlayers
+         s[str(save.DummyList[1])].ActorEvents_20._Pinfo[0] = save.DummyList[2].displayData.P0
+     s = save.DummyList[2].displayData
      if "GN" in save.DummyList[2].displayData:
+         s = save.DummyList[2].displayData
          t = "Gi" in save.DummyList[2].displayData
      else:
          t = false
      if t:
          if null != save.DummyList[2].displayData.GN:
-             n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[2] = save.DummyList[2].displayData.GN
-             n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[3] = save.DummyList[2].displayData.Gi
+             s = save.OtherPlayers
+             s[str(save.DummyList[1])].ActorEvents_20._Pinfo[2] = save.DummyList[2].displayData.GN
+             s = save.OtherPlayers
+             s[str(save.DummyList[1])].ActorEvents_20._Pinfo[3] = save.DummyList[2].displayData.Gi
          else:
-             n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[2] = ""
-             n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[3] = 0
+             s = save.OtherPlayers
+             s[str(save.DummyList[1])].ActorEvents_20._Pinfo[2] = ""
+             s = save.OtherPlayers
+             s[str(save.DummyList[1])].ActorEvents_20._Pinfo[3] = 0
+     s = save.DummyList[2].displayData
      if "SAWLFstats" in save.DummyList[2].displayData:
          if save.DummyList[2].displayData.SAWLFstats[5] > 0:
-             n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[1][5] = round(max(1, min(50, save.DummyList[2].displayData.SAWLFstats[5])))
+             s = save.OtherPlayers
+             s[str(save.DummyList[1])].ActorEvents_20._Pinfo[1][5] = round(max(1, min(50, save.DummyList[2].displayData.SAWLFstats[5])))
          else:
-             n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._Pinfo[1][5] = 1
+             s = save.OtherPlayers
+             s[str(save.DummyList[1])].ActorEvents_20._Pinfo[1][5] = 1
  return 1
```

### `HitChancePCT`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- _ = str(save.UserInfo[0])
- if null != n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy:
-     _ = str(save.UserInfo[0])
-     cache.DNSM.arbAcc4 = save.MonsterDefinitionsGET[n.__cast(n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy.behaviors.getBehavior("ActorEvents_1"), C)._MonsterType]
+ s = save.OtherPlayers
+ temp = str(save.UserInfo[0])
+ if null != s[temp].ActorEvents_20._TargetEnemy:
+     s = cache.DNSM
+     r = save.MonsterDefinitionsGET
+     temp = str(save.UserInfo[0])
+     s.arbAcc4 = r[save.OtherPlayers[temp].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType]
  else:
-     cache.DNSM.arbAcc4 = save.MonsterDefinitionsGET[save.AFKtarget]
- cache.DNSM.arbAcc2 = cache.DNSM.arbAcc4.Defence
+     s = cache.DNSM
+     r = save.MonsterDefinitionsGET
+     s.arbAcc4 = r[save.AFKtarget]
+ s = cache.DNSM
+ s.arbAcc2 = cache.DNSM.arbAcc4.Defence
  if cache.DNSM.arbAcc3 != 0.444:
-     cache.DNSM.arbAcc2 = cache.DNSM.arbAcc3
- cache.DummyNumbersStatManager.arbAcc1 = PlayerAccTot()
+     s = cache.DNSM
+     s.arbAcc2 = cache.DNSM.arbAcc3
+ s = cache.DummyNumbersStatManager
+ s.arbAcc1 = PlayerAccTot()
      / cache.DNSM.arbAcc2
- return if "Monster" == cache.DNSM.arbAcc4.Type
-     then if cache.DummyNumbersStatManager.arbAcc1 >= 0.5
+ if "Monster" == cache.DNSM.arbAcc4.Type:
+     return if cache.DummyNumbersStatManager.arbAcc1 >= 0.5
          then floor(min(100 * (0.95 * cache.DummyNumbersStatManager.arbAcc1 - 0.425), 100)) else 0
-     else if cache.DummyNumbersStatManager.arbAcc1 >= 0.25
-     then floor(min(6 * (cache.DummyNumbersStatManager.arbAcc1 - 0.174) / (cache.DummyNumbersStatManager.arbAcc1 - 0.17 + 9.04) * 100, 100)) else 0
+ elif cache.DummyNumbersStatManager.arbAcc1 >= 0.25:
+     return floor(min(6 * (cache.DummyNumbersStatManager.arbAcc1 - 0.174) / (cache.DummyNumbersStatManager.arbAcc1 - 0.17 + 9.04) * 100, 100))
+ else:
+     return 0
```

### `InitializeNewAwayTime`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- "DailyRewards" in save.TimeAway or save.TimeAway.DailyRewards = 0
- "BookLib" in save.TimeAway or save.TimeAway.BookLib = 0
+ if "DailyRewards" not in save.TimeAway:
+     save.TimeAway.DailyRewards = 0
+ if "BookLib" not in save.TimeAway:
+     save.TimeAway.BookLib = 0
  return 1
```

### `LevelReqPortals`

- **Retuned** `save.save.SceneEvents_n  ->  getValueForScene(save.SceneEvents_n, "_DefaultExpType")`
- **Retuned** `i  ->  index`
- **Retuned** `i  ->  index2`

### `PctMPperSec`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.ManaRegen = 0
- for i in range(floor(save.FoodSlotsOwned)):
-     if "Blank" != save.EquipmentOrder[2][i]
-         and save.EquipmentQuantity[2][i] != 0:
-         cache.DNSM.ManaRegenM = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][i])]
+ for index in range(floor(save.FoodSlotsOwned)):
+     if "Blank" != save.EquipmentOrder[2][index]
+         and save.EquipmentQuantity[2][index] != 0:
+         cache.DNSM.ManaRegenM = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][index])]
          if "ManaRegenBoosts" == cache.DNSM.ManaRegenM.Effect:
-             cache.DNSM.ManaRegen += cache.DNSM.ManaRegenM.Amount
+             index = cache.DNSM
+             index.ManaRegen = cache.DNSM.ManaRegen + cache.DNSM.ManaRegenM.Amount
                  * FoodBonuses(
                      cache.DNSM.ManaRegenM.Effect + "EffectBonus"
                  )
- return if Dungon() != -1 then (cache.DNSM.ManaRegen = 0
+ if Dungon() != -1:
+     cache.DNSM.ManaRegen = 0
      if save.DungItems[46] > 0:
          cache.DNSM.ManaRegen = -85
- if cache.DNSM.DungeonStats.manaGodU > 1:
-     0
+     return if cache.DNSM.DungeonStats.manaGodU > 1 then 0 else 3.8
+         * (
+             1
+             + (
+                 CardBonus(73 = +{% Dungeon MP regen)
+                 + cache.DNSM.ManaRegen
+                 + Labb("SigilBonus", "Blank", 5, 0)
+             ) / 100
+         )
  else:
-     3.8 * (1 + (CardBonus(73 = +{% Dungeon MP regen) + (cache.DNSM.ManaRegen + Labb("SigilBonus", "Blank", 5, 0))) / 100)) else (1 + (cache.DNSM.ManaRegen + Labb("SigilBonus", "Blank", 5, 0)) / 100) * (1 + (Talent(1, 629 = PULSATION) + (Talent(2, 469 = MANA IS LIFE) + CardBonus(51 = +{% MP regen rate))) / 100)
+     return (
+         1
+         + (
+             cache.DNSM.ManaRegen
+             + Labb("SigilBonus", "Blank", 5, 0)
+         ) / 100
+     )
+         * (
+             1
+             + (
+                 Talent(1, 629 = PULSATION)
+                 + Talent(2, 469 = MANA IS LIFE)
+                 + CardBonus(51 = +{% MP regen rate)
+             ) / 100
+         )
```

### `PlayerMoveMapsYOU`

- **Added** `s =`
- **Added** `s`

### `RemoveExistingPlayer`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (save.DummyList[1] != save.UserInfo[0] and s = save.OtherPlayers
- _ = str(save.DummyList[1])
- _ in s):
-     if null != n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._HelmetActor:
-         recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._HelmetActor)
-     if null != n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._WeaponActor:
-         recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._WeaponActor)
-     if null != n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._CapeActor:
-         recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._CapeActor)
-     if null != n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ShirtActor:
-         recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._ShirtActor)
-     if null != n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._PetActor:
-         recycleActor(n.__cast(save.OtherPlayers[str(save.DummyList[1])].behaviors.getBehavior("ActorEvents_20"), z)._PetActor)
-     recycleActor(save.OtherPlayers[str(save.DummyList[1])])
-     _ = str(save.DummyList[1])
-     if _ in save.OtherPlayers:
-         deletes[_]
-     for i in range(len(save.PlayerMoveMaps)):
-         _ = str(save.DummyList[1])
-         if _ in save.PlayerMoveMaps[i]:
-             _ = str(save.DummyList[1])
-             if _ in save.PlayerMoveMaps[i]:
-                 deletes[_]
+ if save.DummyList[1] != save.UserInfo[0]
+     and s = save.OtherPlayers, temp = str(save.DummyList[1]), temp in s:
+     s = save.OtherPlayers
+     if null != s[str(save.DummyList[1])].ActorEvents_20._HelmetActor:
+         s = save.OtherPlayers
+         recycleActor(s[str(save.DummyList[1])].ActorEvents_20._HelmetActor)
+     s = save.OtherPlayers
+     if null != s[str(save.DummyList[1])].ActorEvents_20._WeaponActor:
+         s = save.OtherPlayers
+         recycleActor(s[str(save.DummyList[1])].ActorEvents_20._WeaponActor)
+     s = save.OtherPlayers
+     if null != s[str(save.DummyList[1])].ActorEvents_20._CapeActor:
+         s = save.OtherPlayers
+         recycleActor(s[str(save.DummyList[1])].ActorEvents_20._CapeActor)
+     s = save.OtherPlayers
+     if null != s[str(save.DummyList[1])].ActorEvents_20._ShirtActor:
+         s = save.OtherPlayers
+         recycleActor(s[str(save.DummyList[1])].ActorEvents_20._ShirtActor)
+     s = save.OtherPlayers
+     if null != s[str(save.DummyList[1])].ActorEvents_20._PetActor:
+         s = save.OtherPlayers
+         recycleActor(s[str(save.DummyList[1])].ActorEvents_20._PetActor)
+     s = save.OtherPlayers
+     recycleActor(s[str(save.DummyList[1])])
+     s = save.OtherPlayers
+     temp = str(save.DummyList[1])
+     if temp in save.OtherPlayers:
+         deletes[temp]
+     for index in range(len(save.PlayerMoveMaps)):
+         s = save.PlayerMoveMaps[index]
+         temp = str(save.DummyList[1])
+         if temp in save.PlayerMoveMaps[index]:
+             temp = str(save.DummyList[1])
+             s = save.PlayerMoveMaps[index]
+             if temp in save.PlayerMoveMaps[index]:
+                 deletes[temp]
  return 1
```
