# Pathfinder

1.22 → 1.23. *1 changed.*

### `Pathfinder`

- **Retuned** `i  ->  save._Parent`
- **Retuned** `Engine.engine i.gameAttributes._Parent  ->  save._Path`
- **Retuned** `Engine.engine.gameAttributes._Path  ->  save._Queue`
- **Retuned** `Engine.engine.gameAttributes._Queue = [] Engine.engine.gameAttributes._Visited  ->  save._Visited`
- **Retuned** `Engine.engine.gameAttributes._Current  ->  save._Current, in 2 places`
- **Retuned** `i.gameAttributes._Current  ->  save._Current, in 2 places`

<details><summary>the whole rule</summary>

<pre>
<i>save._Parent</i> = []
<i>save._Path</i> = []
<i>save._Queue</i> = []
<i>save._Visited</i> = []
save._Queue.push(e)
i = 0
s = len(save.NodeNeighbors)
while i &lt; s:
    i += 1
    save._Parent.push(-1)
while len(save._Queue) != 0:
    save._Visited.push(save._Queue[0])
    if save._Queue[0] == t:
        <i>save._Current</i> = t
        while save._Current != e:
            for index in range(len(save.NodeNeighbors[floor(save._Parent[floor(save._Current)])])):
                if save.NodeNeighbors[floor(save._Parent[floor(save._Current)])][index] == save._Current:
                    save._Path.splice(
                        0, 0, index
                    )
            i = Engine.engine
            <i>save._Current</i> = save._Parent[floor(save._Current)]
        return save._Path
    i = 0
    s = save.NodeNeighbors[floor(save._Queue[0])]
    while i &lt; len(s):
        r = s[i]
        i += 1
        if r not in save._Visited:
            save._Parent[floor(r)] = save._Queue[0]
            save._Queue.push(r)
    save._Queue.splice(
        0, 1
    )
return null
</pre>

</details>
