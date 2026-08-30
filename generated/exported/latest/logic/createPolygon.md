# createPolygon

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MbsWireframe](#mbswireframe)

---

### MbsWireframe

**Inputs:** `t` (read, then reused as a counter)

```python
while temp < r:
    o = t[temp]
    s.push(new B2Vec2(Engine.toPhysicalUnits(o.x), Engine.toPhysicalUnits(o.y)))
    temp += 1
t = ShapeReader.getWidth(s)
r = ShapeReader.getHeight(s)
temp = []
for m in range((len(s) + 1)):
    e = new B2EdgeShape(s[m % len(s)], s[(m + 1) % len(s)])
    temp.push(e)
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
s = new IntMap()
new IntMap()[0] = temp
s[1] = t
s[2] = r
return s
```

**Uses:** `push`  

**Engine residue:** `engine-namespace`, `uncounted-loop`
