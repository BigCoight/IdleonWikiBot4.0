# ArbitraryCode5Inputs

14 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [add](#add)
- [addDECAY](#adddecay)
- [addLower](#addlower)
- [bigBase](#bigbase)
- [bigBaseLower](#bigbaselower)
- [decay](#decay)
- [decayLower](#decaylower)
- [decayMulti](#decaymulti)
- [decayMultiLower](#decaymultilower)
- [intervalAdd](#intervaladd)
- [intervalAddLower](#intervaladdlower)
- [PtsSpentOnGuildBonus](#ptsspentonguildbonus)
- [reduce](#reduce)
- [reduceLower](#reducelower)

---

### add

**Inputs:** `t`, `i`, `n`

```python
if i != 0 then ((t + i) / i + 0.5 * (n - 1)) / (t / i) * n * t else t * n
```

### addDECAY

**Inputs:** `t`, `n`

```python
if n < 50001 then t * n else t
  * min(50000, n) + (n - 50000) / (n - 50000 + 150000)
  * t * 50000
```

### addLower

**Inputs:** `t`, `i`, `n`

```python
t + i * (n + 1)
```

### bigBase

**Inputs:** `t`, `i`, `n`

```python
t + i * n
```

### bigBaseLower

**Inputs:** `i`

```python
i
```

### decay

**Inputs:** `t`, `i`, `n`

```python
t * n / (n + i)
```

### decayLower

**Inputs:** `t`, `i`, `n`

```python
t * (n + 1) / (n + 1 + i) - t * n / (n + i)
```

### decayMulti

**Inputs:** `t`, `i`, `n`

```python
1 + t * n / (n + i)
```

### decayMultiLower

**Inputs:** `t`, `i`, `n`

```python
t * (n + 1) / (n + 1 + i) - t * n / (n + i)
```

### intervalAdd

**Inputs:** `t`, `i`, `n`

```python
t + floor(n / i)
```

### intervalAddLower

**Inputs:** `i`, `n`

```python
max(floor((n + 1) / i), 0) - max(floor(n / i), 0)
```

### PtsSpentOnGuildBonus

**Inputs:** `t`, `i`, `n`

```python
((t + i) / i + 0.5 * (n - 1)) / (t / i) * n * t - i * n
```

### reduce

**Inputs:** `t`, `i`, `n`

```python
t - i * n
```

### reduceLower

**Inputs:** `t`, `i`, `n`

```python
t - i * (n + 1)
```
