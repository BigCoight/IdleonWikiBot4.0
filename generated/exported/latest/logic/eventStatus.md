# eventStatus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [eventStatus](#eventstatus)

---

### eventStatus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if "Snowgoog" == FirebaseStorage.getServerVarLoadString("EventActive")
    and (
        save.NONdummies[10] < 1799654400000
        or save.NONdummies[10] < 1799654400000 + 86400000
        * max(0, FirebaseStorage.getServerVarLoad("EventTimerBypass"))
    ) then "On" else "NahOff"
```

**Reads:** `NONdummies`  
