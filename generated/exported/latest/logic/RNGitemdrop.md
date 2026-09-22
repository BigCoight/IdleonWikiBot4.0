# RNGitemdrop

8 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllOrange](#allorange)
- [EnhancerSoldRNG](#enhancersoldrng)
- [NPCshop](#npcshop)
- [Purple4](#purple4)
- [RandomBlue](#randomblue)
- [RandomGreen](#randomgreen)
- [RandomGrey](#randomgrey)
- [SingleCut](#singlecut)

---

### AllOrange

```python
Engine.engine.gameAttributes.DummyList2 = i
if save.DungUpg[0][45] != -1:
    cache.DNSM.RNGdropSourceDN1 = 45
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
if save.DungUpg[0][46] != -1:
    cache.DNSM.RNGdropSourceDN1 = 46
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
if save.DungUpg[0][47] != -1:
    cache.DNSM.RNGdropSourceDN1 = 47
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `push`  
**Reads:** `DNSM`, `DummyList2`, `DungUpg`  

### EnhancerSoldRNG

```python
Engine.engine.gameAttributes.DummyList2 = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", 4)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", 4)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  

**Engine residue:** `uncounted-loop`

### NPCshop

```python
Engine.engine.gameAttributes.DummyList2 = i
e = 0
while e < round(2 + randomFloatBetween(0.335, 0.6) * DungeonCalc("TraitBonus", 19)):
    e += 1
    n = cache.DNSM
    i = DungeonCalc("RNGdropID", 4)
    n.RNGdropSourceDN1 = i
    while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
        i = cache.DNSM
        i.RNGdropSourceDN1 = DungeonCalc("RNGdropID", 4)
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  

**Engine residue:** `uncounted-loop`

### Purple4

```python
Engine.engine.gameAttributes.DummyList2 = i
e = 0
while e < 4:
    e += 1
    n = cache.DNSM
    i = DungeonCalc("RNGdropID", -4)
    n.RNGdropSourceDN1 = i
    t = 0
    while t < 10 and (t++, cache.DNSM.RNGdropSourceDN1 in save.DummyList2):
        i = cache.DNSM
        i.RNGdropSourceDN1 = DungeonCalc("RNGdropID", -4)
    save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  

**Engine residue:** `post-increment`, `uncounted-loop`

### RandomBlue

```python
Engine.engine.gameAttributes.DummyList2 = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", -3)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", -3)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  

**Engine residue:** `uncounted-loop`

### RandomGreen

```python
Engine.engine.gameAttributes.DummyList2 = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", -2)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", -2)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  

**Engine residue:** `uncounted-loop`

### RandomGrey

```python
Engine.engine.gameAttributes.DummyList2 = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", 0)
while cache.DNSM.RNGdropSourceDN1 in save.DummyList2:
    cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", 0)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  

**Engine residue:** `uncounted-loop`

### SingleCut

```python
Engine.engine.gameAttributes.DummyList2 = i
cache.DNSM.RNGdropSourceDN1 = DungeonCalc("RNGdropID", -1)
save.DummyList2.push(cache.DNSM.RNGdropSourceDN1)
```

**Uses:** `DungeonCalc`, `push`  
**Reads:** `DNSM`, `DummyList2`  
