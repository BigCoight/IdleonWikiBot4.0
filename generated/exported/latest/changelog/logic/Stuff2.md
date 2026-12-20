# Stuff2

1.26 → 1.27. *2 changed.*

### `GoldCapeVinesOwned`

- **Added** Summoning("EventShopOwned", 69, 0), additive
  <br>`+ Summoning("EventShopOwned", 69, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    1
    + save.OptionsListAccount[669]
    + 3 * Thingies(&quot;Have_ban_o&quot;, 0, 0)
    <b>+ Summoning(&quot;EventShopOwned&quot;, 69, 0)</b>
)
</pre>

</details>

### `PetBonusTokensOwned`

- **Added** save.OptionsListAccount[674], additive, capped at 1
  <br>`+ min(1, save.OptionsListAccount[674])`

<details><summary>the whole rule</summary>

<pre>
return round(
    min(1, save.OptionsListAccount[605])
    + min(1, save.OptionsListAccount[615])
    <b>+ min(1, save.OptionsListAccount[674])</b>
)
</pre>

</details>
