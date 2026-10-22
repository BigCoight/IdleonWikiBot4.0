# Thingies

1.23b → 1.24. *2 changed.*

### `ExtraInventory`

- **Added** Summoning("EventShopOwned", 59, 0), additive, 2 per unit
  <br>`+ 2 * Summoning("EventShopOwned", 59, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    3 * Summoning(&quot;EventShopOwned&quot;, 12, 0)
    + 8 * Thingies(&quot;Have_bon_f&quot;, 0, 0)
    + 15 * Thingies(&quot;Have_bon_x&quot;, 0, 0)
    + 19 * Thingies(&quot;Have_bon_y&quot;, 0, 0)
    <b>+ 2 * Summoning(&quot;EventShopOwned&quot;, 59, 0)</b>
)
</pre>

</details>

### `FriendBonusSlots`

- **Added** Summoning("EventShopOwned", 67, 0), additive
  <br>`+ Summoning("EventShopOwned", 67, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(min(20, 2 + (Companions(44 = Spearfish) + (2 * Companions(30 = Mr Pig) + Summoning(&quot;EventShopOwned&quot;, 22, 0) <b>+ Summoning(&quot;EventShopOwned&quot;, 67, 0</b>))))<b>)</b>
</pre>

</details>
