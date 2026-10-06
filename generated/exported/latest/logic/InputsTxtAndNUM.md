# InputsTxtAndNUM

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GuildGpREQ](#guildgpreq)
- [GuildGpREQprev](#guildgpreqprev)
- [GuildLv](#guildlv)

---

### GuildGpREQ

**Inputs:** `t`

```python
cache.DNSM.InputTXTreturn = 0
e = 0
while e < 100:
    if not (t >= 100 * ((i = e++) + 1) * pow(1.21, i)):
        cache.DNSM.InputTXTreturn = 100 * (i + 1) * pow(1.21, i)
        break
```

**Reads:** `DNSM`  

**Engine residue:** `post-increment`, `uncounted-loop`

### GuildGpREQprev

**Inputs:** `t`

```python
cache.DNSM.InputTXTreturn = 0
e = 0
while e < 100:
    if not (t >= 100 * ((i = e++) + 1) * pow(1.21, i)):
        cache.DNSM.InputTXTreturn = 100 * i * pow(1.21, i - 1)
        break
```

**Reads:** `DNSM`  

**Engine residue:** `post-increment`, `uncounted-loop`

### GuildLv

**Inputs:** `t`

```python
cache.DNSM.InputTXTreturn = 0
cache.DNSM.InputTXTreturn = 1
for index in range(100):
    if not (t >= 100 * (index + 1) * pow(1.21, index)):
        cache.DNSM.InputTXTreturn = min(index + 1, 45)
        break
```

**Reads:** `DNSM`  
