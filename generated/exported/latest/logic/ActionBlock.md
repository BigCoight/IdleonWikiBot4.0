# ActionBlock

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [InitItemDefinitions](#inititemdefinitions)

---

### InitItemDefinitions

```python
r = Engine.engine
r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions4.get())
g = keys(save.DummyMap)
d = len(g)
b = 0
while b < d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
r = Engine.engine
r.gameAttributes.DummyMap = new StringMap()
r = Engine.engine
r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions5.get())
d = len(g = keys(save.DummyMap))
b = 0
while b < d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
r = Engine.engine
r.gameAttributes.DummyMap = new StringMap()
r = Engine.engine
r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions6.get())
d = len(g = keys(save.DummyMap))
b = 0
while b < d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
r = Engine.engine
r.gameAttributes.DummyMap = new StringMap()
```

**Reads:** `DummyMap`, `ItemDefinitionsGET`  

**Engine residue:** `post-increment`, `uncounted-loop`
