# BinaryTXT

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BinaryTXT](#binarytxt)

---

### BinaryTXT

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
cache.DNSM.BinaryTXTlist = []
for index in range(len(e)):
    if "1" == e.charAt(index):
        cache.DNSM.BinaryTXTlist.push(1)
    else:
        cache.DNSM.BinaryTXTlist.push(0)
return cache.DNSM.BinaryTXTlist
```

**Uses:** `charAt`, `push`  
**Reads:** `DNSM`  

**Engine residue:** `engine-namespace`
