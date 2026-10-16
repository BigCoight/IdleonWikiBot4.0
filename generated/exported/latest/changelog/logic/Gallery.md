# Gallery

1.22 → 1.23. *2 changed.*

### `NametagX_inTown`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
GalleryDL_entry = cache.DNSM.GalleryDL[round(cache.DNSM.GalleryDN1)]
<s>return</s>cache.DNSM.GalleryDL.splice(
    0, 0, 0
)
<i>return</i> round(
    1940
    + 16 * floor(max(0, Gallery(&quot;PodiumsOwned&quot;, 0, 0) - 10) / 2)
    + (
        cache.DNSM.GalleryDN2 * (t - GalleryDL_entry)
        - cache.DNSM.GalleryDN2 / 2
        * min(
            cache.DNSM.GalleryNametagsOwned - GalleryDL_entry,
            cache.DNSM.GalleryDL[round(cache.DNSM.GalleryDN1 + 1)] - GalleryDL_entry
        )
    )
)
</pre>

</details>

### `PodiumsOwned_Lv4`

- **Added** `+ min(1, floor(save.Sailing[3][33] / 7))`
- **Added** Thingies("Have_ban_m", 0, 0), additive
  <br>`+ Thingies("Have_ban_m", 0, 0)`

<details><summary>the whole rule</summary>

<pre>
return round(
    min(1, Companions(28 = RIP Tide))
    + min(1, CompLV2(28))
    + Summoning(&quot;EventShopOwned&quot;, 29, 0)
    + min(1, floor(save.Sailing[3][33] / 6))
    <b>+ min(1, floor(save.Sailing[3][33] / 7))</b>
    <b>+ Thingies(&quot;Have_ban_m&quot;, 0, 0)</b>
)
</pre>

</details>
