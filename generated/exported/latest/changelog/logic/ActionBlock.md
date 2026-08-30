# ActionBlock

1.20b → 1.20c. *1 changed.*

### `InitItemDefinitions`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  r = Engine.engine
  r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions4.get())
  g = keys(save.DummyMap)
  d = len(g)
  b = 0
- for (b < d):
+ while b < d:
      N = g[b++]
      save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
  r = Engine.engine
  r.gameAttributes.DummyMap = new StringMap()
  r = Engine.engine
  r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions5.get())
  d = len(g = keys(save.DummyMap))
  b = 0
- for (b < d):
+ while b < d:
      N = g[b++]
      save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
  r = Engine.engine
  r.gameAttributes.DummyMap = new StringMap()
  r = Engine.engine
  r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions6.get())
  d = len(g = keys(save.DummyMap))
  b = 0
- for (b < d):
+ while b < d:
      N = g[b++]
      save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
  r = Engine.engine
  r.gameAttributes.DummyMap = new StringMap()
```
