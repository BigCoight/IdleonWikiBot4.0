# createPolygon

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MbsWireframe](#mbswireframe)

---

### MbsWireframe

```
for (_ < ShapeReader.getHeight(s)):
    o = ShapeReader.getWidth(s)[_]
    s.push(new B2Vec2(Engine.toPhysicalUnits(o.x), Engine.toPhysicalUnits(o.y)))
    ++_
_ = []
for m in range(len(s) + 1):
    e = new B2EdgeShape(s[m % len(s)], s[(m + 1) % len(s)])
    _.push(e)
    e.m_hasVertex0 = true
    e.m_hasVertex3 = true
    o = s[(m - 1) % len(s)]
    m = s[(m + 2) % len(s)]
    if null == o:
        o = s[len(s) - 1]
    if null == m:
        m = s[0]
    e.m_v0 = o
    e.m_v3 = m
s = _
new IntMap()[0] = _
s[1] = ShapeReader.getWidth(s)
s[2] = ShapeReader.getHeight(s)
return s
```

**Uses:** `push`  

**Engine residue:** `engine-namespace`, `uncounted-loop`
