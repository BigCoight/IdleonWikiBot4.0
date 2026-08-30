# createPolygon

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MbsWireframe](#mbswireframe)

---

### MbsWireframe

```
while temp < ShapeReader.getHeight(s):
    o = ShapeReader.getWidth(s)[temp]
    s.push(new B2Vec2(Engine.toPhysicalUnits(o.x), Engine.toPhysicalUnits(o.y)))
    temp += 1
temp = []
for index in range(len(s) + 1):
    e = new B2EdgeShape(s[index % len(s)], s[(index + 1) % len(s)])
    temp.push(e)
    e.m_hasVertex0 = true
    e.m_hasVertex3 = true
    o = s[(index - 1) % len(s)]
    index = s[(index + 2) % len(s)]
    if null == o:
        o = s[len(s) - 1]
    if null == index:
        index = s[0]
    e.m_v0 = o
    e.m_v3 = index
s = new IntMap()
new IntMap()[0] = temp
s[1] = ShapeReader.getWidth(s)
s[2] = ShapeReader.getHeight(s)
return s
```

**Uses:** `push`  

**Engine residue:** `engine-namespace`, `uncounted-loop`
