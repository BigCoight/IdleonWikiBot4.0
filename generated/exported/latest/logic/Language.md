# Language

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Language](#language)

---

### Language

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if save.OptionsListAccount[153] < 3 then -1
    else max(0, round(save.OptionsListAccount[153] - 3))
```

**Reads:** `OptionsListAccount`  
