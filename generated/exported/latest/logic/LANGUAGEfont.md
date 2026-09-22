# LANGUAGEfont

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [LANGUAGEfont](#languagefont)

---

### LANGUAGEfont

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if save.OptionsListAccount[153] < 3 or round(save.OptionsListAccount[153] - 3) == 2:
    return getFont(616)
elif round(save.OptionsListAccount[153] - 3) == 3:
    return getFont(621)
elif round(save.OptionsListAccount[153] - 3) == 4:
    return getFont(622)
else:
    return getFont(616)
```

**Reads:** `OptionsListAccount`  
