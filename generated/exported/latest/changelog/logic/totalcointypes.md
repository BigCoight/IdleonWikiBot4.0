# totalcointypes

1.22 → 1.23. *1 changed.*

### `totalcointypes`

- **Retuned** a constant, 20 becomes 25
  <br>`20  ->  25`
- **Retuned** a constant, 25 becomes 30
  <br>`25  ->  30`
- **Retuned** a constant, 24 becomes 29
  <br>`24  ->  29`
- **Retuned** a constant, 4 becomes 5
  <br>`4  ->  5`

<details><summary>the whole rule</summary>

<pre>
if e == 0:
    return <i>25</i>
elif e == 1:
    return <i>30</i>
elif e == 2:
    return <i>29</i>
elif e == 3:
    return <i>5</i>
else:
    return 0
</pre>

</details>
