# Tower2Stats

2 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BaseTowerCost](#basetowercost)
- [StatueGoldCost](#statuegoldcost)

---

### BaseTowerCost

**Inputs:** `t`

```python
if t == 0 then 2 else if t == 1 then 4 else if t == 2 then 7 else if t == 3 then 13 else if t == 4 then 20 else if t == 5 then 10 else if t == 6 then 40 else if t == 7 then 70 else if t == 8 then 125 else 1
```

### StatueGoldCost

**Inputs:** `i`

```python
floor(min(pow(100000 + 25000 * i, 0.95 + 0.03 * i), 2100000000))
```
