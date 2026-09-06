# cauldronp2wbonuses

5 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CauldronBonus](#cauldronbonus)
- [CauldronCosts](#cauldroncosts)
- [CauldronLvMAX](#cauldronlvmax)
- [LiquidCauldronLvReq](#liquidcauldronlvreq)
- [VialAttempts](#vialattempts)

---

### CauldronBonus

**Inputs:** `t`, `i`, `s`

```python
(
    if t < 2 then r = cache.DNSM,
    temp = CustomLists.CauldronP2Wbonuses[floor(t)][floor(s)]
    else r = cache.DNSM,
    temp = CustomLists.CauldronP2Wbonuses[floor(t)][floor(i)], r.Cauldp2wDL1 = temp,
    if t == 0 then r = cache.DNSM,
    temp = save.CauldronP2W[0][floor(s + 3 * i)] else if t == 1
    then r = cache.DNSM,
    temp = save.CauldronP2W[1][floor(s + 2 * i)] else if t == 2
    then r = cache.DNSM,
    temp = save.CauldronP2W[2][floor(i)]
    else r = cache.DNSM,
    temp = save.CauldronP2W[3][floor(i)], r.Cauldp2wDN1 = temp,
    max(
        0,
        ArbitraryCode5Inputs(
            str(cache.DNSM.Cauldp2wDL1[2]),
            cache.DNSM.Cauldp2wDL1[0],
            cache.DNSM.Cauldp2wDL1[1],
            cache.DNSM.Cauldp2wDN1, 0, 0
        )
    )
)
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CauldronP2W`, `CustomLists`, `DNSM`  

### CauldronCosts

**Inputs:** `t`, `i`, `s`

```python
CauldronP2W_entry2 = save.CauldronP2W[1][floor(s + 2 * i)]
CauldronP2W_entry = save.CauldronP2W[0][floor(s + 3 * i)]
return if t == 0 then if s == 0 then round(2500
  * pow(1.15 - 0.117 * CauldronP2W_entry
  / (100 + CauldronP2W_entry), CauldronP2W_entry)) else if s == 1 then round(3200
  * pow(1.18 - 0.145 * CauldronP2W_entry
  / (100 + CauldronP2W_entry), CauldronP2W_entry)) else round(3750
  * pow(1.2 - 0.14 * CauldronP2W_entry
  / (100 + CauldronP2W_entry), CauldronP2W_entry)) else if t == 1 then if s == 0 then round(2500
  * pow(1.19 - 0.135 * CauldronP2W_entry2
  / (100 + CauldronP2W_entry2), CauldronP2W_entry2)) else round(3500
  * pow(1.2 - 0.13 * CauldronP2W_entry2
  / (100 + CauldronP2W_entry2), CauldronP2W_entry2)) else if t == 2 then if i == 0
    then round(10000 * pow(2, save.CauldronP2W[2][floor(i)]))
    else round(5000 * pow(1.25, save.CauldronP2W[2][floor(i)]))
    else round(
        (4000 + 2000 * i)
        * pow(
            1.15 - (0.1 - 0.01 * i)
            * save.CauldronP2W[3][floor(i)]
            / (100 + save.CauldronP2W[3][floor(i)]),
            save.CauldronP2W[3][floor(i)]
        )
    )
```

**Reads:** `CauldronP2W`  

### CauldronLvMAX

**Inputs:** `t`, `i`, `s`

```python
(
    if t == 0 then if s == 0
    then cache.DNSM.Cauldp2wDN1 = 150 else if s == 1
    then cache.DNSM.Cauldp2wDN1 = 125
    else cache.DNSM.Cauldp2wDN1 = 100 else if t == 1 then if s == 0
    then cache.DNSM.Cauldp2wDN1 = 100
    else cache.DNSM.Cauldp2wDN1 = 80 else if t == 2
    then cache.DNSM.Cauldp2wDN1 = if i == 0 then 15 else 45
    else cache.DNSM.Cauldp2wDN1 = save.PixelHelperActor[5].ActorEvents_232._GenINFO[86],
    cache.DNSM.Cauldp2wDN1
)
```

**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### LiquidCauldronLvReq

**Inputs:** `t`

```python
if t == 3 then 80 else if t == 2 then 35 else if t == 1 then 20 else 0
```

### VialAttempts

```python
round(3 + cauldronp2wbonuses("CauldronBonus", 2, 0, "0"))
```

**Uses:** `cauldronp2wbonuses`  
