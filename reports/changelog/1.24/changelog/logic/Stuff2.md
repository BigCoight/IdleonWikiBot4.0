# Stuff2

1.23b → 1.24. *1 changed.*

### `SupernovaStocked`

- **Retuned** a constant, 2 becomes 1
  <br>`2  ->  1`

<details><summary>the whole rule</summary>

<pre>
return floor(min(<i>1</i>, 1 + floor(save.ServerGemsReceived / 50000)))
</pre>

</details>
