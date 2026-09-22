# FontyType

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Gambit](#gambit)

---

### Gambit

**Presentation:** which font a value is drawn in, by which kind it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 0
    then getFont(223) else if t == 1
    then getFont(475) else if t == 2
    then getFont(352) else if t == 3
    then getFont(315) else if t == 4
    then getFont(137)
    else getFont(109)
```
