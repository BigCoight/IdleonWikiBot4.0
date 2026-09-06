# killmonsterQuest

14 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [acornTD](#acorntd)
- [caveB](#caveb)
- [caveC](#cavec)
- [goblinGTD](#goblingtd)
- [moonman](#moonman)
- [moonmanTD](#moonmantd)
- [poopSmall](#poopsmall)
- [w5a1](#w5a1)
- [w5a2](#w5a2)
- [w5a3](#w5a3)
- [w5a4](#w5a4)
- [w5b6](#w5b6)
- [w5c1](#w5c1)
- [w6a5](#w6a5)

---

### acornTD

```python
(
    save.Tasks[5][2] == 6
    or save.Tasks[5][2] == 11
)
    and TaskProgress(2, 8, "add", 1)
```

**Uses:** `TaskProgress`  
**Reads:** `Tasks`  

### caveB

**Inputs:** `t`

```python
(
    save.Holes[11][27] = save.Holes[11][27]
    + t * Holes("XtraMushKillz", 0, 0), save.Holes[11][28] = save.Holes[11][28]
    + t * Holes("XtraMushKillz", 0, 0)
)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### caveC

**Inputs:** `t`

```python
save.Holes[11][63] = save.Holes[11][63] + t
```

**Reads:** `Holes`  

### goblinGTD

```python
(
    save.Tasks[5][2] == 4
    or save.Tasks[5][2] == 11
)
    and TaskProgress(2, 8, "add", 1)
```

**Uses:** `TaskProgress`  
**Reads:** `Tasks`  

### moonman

**Inputs:** `t`

```python
save.QuestComplete.Djonnut2 == 0
    and (
        save.QuestStatus.Djonnut2[0] = save.QuestStatus.Djonnut2[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### moonmanTD

```python
(
    save.Tasks[5][2] == 5
    or save.Tasks[5][2] == 11
)
    and TaskProgress(2, 8, "add", 1)
```

**Uses:** `TaskProgress`  
**Reads:** `Tasks`  

### poopSmall

```python
save.Tasks[5][0] == 0
    and TaskProgress(0, 8, "add", 1)
```

**Uses:** `TaskProgress`  
**Reads:** `Tasks`  

### w5a1

**Inputs:** `t`

```python
save.QuestComplete.Slargon1 == 0
    and (
        save.QuestStatus.Slargon1[0] = save.QuestStatus.Slargon1[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### w5a2

**Inputs:** `t`

```python
save.QuestComplete.Slargon2 == 0
    and (
        save.QuestStatus.Slargon2[0] = save.QuestStatus.Slargon2[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### w5a3

**Inputs:** `t`

```python
save.QuestComplete.Slargon3 == 0
    and (
        save.QuestStatus.Slargon3[0] = save.QuestStatus.Slargon3[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### w5a4

**Inputs:** `t`

```python
save.QuestComplete.Slargon4 == 0
    and (
        save.QuestStatus.Slargon4[0] = save.QuestStatus.Slargon4[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### w5b6

**Inputs:** `t`

```python
save.QuestComplete.Tired_Mole1 == 0
    and (
        save.QuestStatus.Tired_Mole1[0] = save.QuestStatus.Tired_Mole1[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### w5c1

**Inputs:** `t`

```python
save.QuestComplete.Tired_Mole2 == 0
    and (
        save.QuestStatus.Tired_Mole2[0] = save.QuestStatus.Tired_Mole2[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  

### w6a5

**Inputs:** `t`

```python
save.QuestComplete.Woodlin_Elder1 == 0
    and (
        save.QuestStatus.Woodlin_Elder1[0] = save.QuestStatus.Woodlin_Elder1[0] + t
    )
```

**Reads:** `QuestComplete`, `QuestStatus`  
