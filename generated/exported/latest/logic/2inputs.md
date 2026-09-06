# 2inputs

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [WorshipMobHpMulti](#worshipmobhpmulti)
- [Xspace](#xspace)
- [Yspace](#yspace)

---

### WorshipMobHpMulti

**Inputs:** `t`, `i`

```python
pow(3, t - 2) * pow(3 + 0.3 * i, i)
```

### Xspace

**Inputs:** `t`, `i`

```python
t - floor(t / i) * i
```

### Yspace

**Inputs:** `t`, `i`

```python
floor(t / i)
```
