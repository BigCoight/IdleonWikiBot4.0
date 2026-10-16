# add_new_player_to_database

1.22 → 1.23. *1 changed.*

### `add_new_player_to_database`

- **Retuned** `t = Engine.engine t.gameAttributes.DummyMap  ->  save.DummyMap`

<details><summary>the whole rule</summary>

<pre>
<i>save.DummyMap</i> = new StringMap()
t = save.DummyMap
t.AttackLoadout = FirebaseStorage.deepCopyList(save.AttackLoadout)
t = save.DummyMap
… 103 unchanged lines
</pre>

</details>
