# mapToList

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [keys](#keys)

---

### keys

**Inputs:** `e`

```python
t = e
a = 0
while a < len((t = keys(t))):
    s = t[a++]
    i.push(s)
```

**Uses:** `push`  

**Engine residue:** `engine-namespace`, `post-increment`, `uncounted-loop`
