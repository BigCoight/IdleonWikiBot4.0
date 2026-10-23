# JellyOperation

1.23b → 1.24. *4 changed.*

### `BossAtkCD`

- **Removed** the `floor` on `t / 6`
  <br>`floor(t / 6)`

<details><summary>the whole rule</summary>

<pre>
return max(10, 120 - <s>20 * floor(</s>t / 6 <b>* 20</b>)<s>)</s>
</pre>

</details>

### `CurrencyMulti`

- **Added** `Summoning("EventShopOwned", 56, 0)`, a factor of ×2 when on
  <br>`* (1 + Summoning("EventShopOwned", 56, 0))`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        JellyOperation(&quot;UpgradeQTY&quot;, 23, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 24, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 25, 0)
        + JellyOperation(&quot;UpgradeQTY&quot;, 33, 0) * JellyOperation(&quot;CellLV_tot&quot;, 0, 0) + 11
    ) / 100
)
    * (1 + ArcadeBonus(72 = }x Jelly Bloodcells) / 100)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 187, 0) / 100)
    * (1 + JellyOperation(&quot;FeverBonus&quot;, 2, 0) / 100)
    * (1 + Thingies(&quot;Have_ban_j&quot;, 0, 0))
    * (1 + JellyOperation(&quot;RoG_BonusQTY&quot;, 24, 0) / 100)
    * JellyOperation(&quot;DPSmulti&quot;, 23, 0)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 26, 0) / 100)
    * (1 + JellyOperation(&quot;UpgradeQTY&quot;, 27, 0) / 100)
    <b>* (1 + Summoning(&quot;EventShopOwned&quot;, 56, 0))</b>
    * (1 + AtomCollider(&quot;AtomBonuses&quot;, 15, 0) / 100)
</pre>

</details>

### `FeverBonus`

- **Retuned** a constant, 100 becomes 300, in the branch for `t == 2`
  <br>`100  ->  300`

<details><summary>the whole rule</summary>

<pre>
if save.Research[7][13] != t
    or JellyOperation(&quot;FEVERunlocked&quot;, 0, 0) != 1:
    return 0
elif t == 0:
    return save.PixelHelperActor[27].ActorEvents_741._GenINFO[240]
elif t == 1<i>:</i>
    <i>return 100</i>
<i>elif</i> t == 2<i>:</i>
    <i>return 300</i>
<i>elif</i> t == 3:
    return 100
elif t == 4:
    return if i == 0 then 50 else 25
elif t == 5:
    return 40
else:
    return 0
</pre>

</details>

### `SlotPurchasesLeft`

- **Added** `Summoning("EventShopOwned", 57, 0)`, adding 3 when on
  <br>`+ 3 * Summoning("EventShopOwned", 57, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    JellyOperation(&quot;UpgradeQTY&quot;, 9, 0)
    + (
        JellyOperation(&quot;UpgradeQTY&quot;, 8, 0)
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 44, 0)
        + Thingies(&quot;Have_ban_j&quot;, 0, 0)
        + min(3, ceil(save.Spelunk[18][41] / 2))
        <b>+ 3 * Summoning(&quot;EventShopOwned&quot;, 57, 0)</b>
    )
    - len(save.Research[18])
)
</pre>

</details>
