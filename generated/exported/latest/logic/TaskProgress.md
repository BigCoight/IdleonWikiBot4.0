# TaskProgress

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [add](#add)
- [Guild](#guild)
- [total](#total)

---

### add

**Inputs:** `e`, `t`, `n`

```python
save.Tasks[0][floor(e)][floor(t)] += n
```

**Reads:** `Tasks`  

### Guild

**Inputs:** `e`, `t`, `n`

```python
for index in range(9):
    if save.GuildTasks[index + 1][0] == t:
        if e == -1:
            if n > save.GuildTasks[index + 1][2]:
                save.GuildTasks[index + 1][2] = round(n)
        else:
            save.GuildTasks[index + 1][2] = round(save.GuildTasks[index + 1][2] + n)
            if t == 5:
                ActionBlock(
                    "ShimmerTrial", "no", 21,
                    save.GuildTasks[index + 1][2]
                )
        break
```

**Uses:** `ActionBlock`  
**Reads:** `GuildTasks`  

### total

**Inputs:** `e`, `t`, `n`

```python
save.Tasks[0][floor(e)][floor(t)] = n
```

**Reads:** `Tasks`  
