# Pathfinder

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Pathfinder](#pathfinder)

---

### Pathfinder

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t` (read, then reused as a counter)

```python
i = Engine.engine
i.gameAttributes._Parent = []
Engine.engine.gameAttributes._Path = []
Engine.engine.gameAttributes._Queue = []
Engine.engine.gameAttributes._Visited = []
save._Queue.push(e)
i = 0
s = len(save.NodeNeighbors)
while i < s:
    i += 1
    save._Parent.push(-1)
while len(save._Queue) != 0:
    save._Visited.push(save._Queue[0])
    if save._Queue[0] == t:
        Engine.engine.gameAttributes._Current = t
        while save._Current != e:
            for index in range(len(save.NodeNeighbors[floor(save._Parent[floor(save._Current)])])):
                if save.NodeNeighbors[floor(save._Parent[floor(save._Current)])][index] == save._Current:
                    save._Path.splice(
                        0, 0, index
                    )
            i = Engine.engine
            i.gameAttributes._Current = save._Parent[floor(save._Current)]
        return save._Path
    i = 0
    s = save.NodeNeighbors[floor(save._Queue[0])]
    while i < len(s):
        r = s[i]
        i += 1
        if r not in save._Visited:
            save._Parent[floor(r)] = save._Queue[0]
            save._Queue.push(r)
    save._Queue.splice(
        0, 1
    )
return null
```

**Uses:** `push`, `splice`  
**Reads:** `NodeNeighbors`, `_Current`, `_Parent`, `_Path`, `_Queue`, `_Visited`  

**Engine residue:** `uncounted-loop`
