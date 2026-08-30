# createPolygon

1.20b → 1.20c. *1 changed.*

### `MbsWireframe`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- for (_ < ShapeReader.getHeight(s)):
-     o = ShapeReader.getWidth(s)[_]
+ while temp < ShapeReader.getHeight(s):
+     o = ShapeReader.getWidth(s)[temp]
      s.push(new B2Vec2(Engine.toPhysicalUnits(o.x), Engine.toPhysicalUnits(o.y)))
-     ++_
- _ = []
- for m in range(len(s) + 1):
-     e = new B2EdgeShape(s[m % len(s)], s[(m + 1) % len(s)])
-     _.push(e)
+     temp += 1
+ temp = []
+ for index in range(len(s) + 1):
+     e = new B2EdgeShape(s[index % len(s)], s[(index + 1) % len(s)])
+     temp.push(e)
      e.m_hasVertex0 = true
      e.m_hasVertex3 = true
-     o = s[(m - 1) % len(s)]
-     m = s[(m + 2) % len(s)]
+     o = s[(index - 1) % len(s)]
+     index = s[(index + 2) % len(s)]
      if null == o:
          o = s[len(s) - 1]
-     if null == m:
-         m = s[0]
+     if null == index:
+         index = s[0]
      e.m_v0 = o
-     e.m_v3 = m
- s = _
- new IntMap()[0] = _
+     e.m_v3 = index
+ s = new IntMap()
+ new IntMap()[0] = temp
  s[1] = ShapeReader.getWidth(s)
  s[2] = ShapeReader.getHeight(s)
  return s
```
