# Gallery

1.26 → 1.27. *1 changed.*

### `InitializeNametagBonuses`

- **Added** a branch for `Summoning("EventShopOwned", 72, 0) == 1`: `cache.DNSM.GalleryDT = "1,1.6,2,2.3,3"`, in the branch for `i`, the branch for `save.Spelunk[17 = Nametag copies owned][temp] >= 1`
  <br>`cache.DNSM.GalleryDT = "1,1.6,2,2.3,3"`

<details><summary>the whole rule</summary>

<pre>
… 10 unchanged lines
        if save.Spelunk[17 = Nametag copies owned][temp] &gt;= 1:
            cache.DNSM.GalleryDN1 = temp
            cache.DNSM.GalleryDT = &quot;1,1.6,2,2.3,2.5&quot;
            <b>if Summoning(&quot;EventShopOwned&quot;, 72, 0) == 1:</b>
                <b>cache.DNSM.GalleryDT = &quot;1,1.6,2,2.3,3&quot;</b>
            n = cache.DNSM
            n.GalleryDN2 = str(cache.DNSM.GalleryDT).split(&quot;,&quot;)[floor(min(4, round(save.Spelunk[17 = Nametag copies owned][temp] - 1)))]
            s = cache.DNSM
… 31 unchanged lines
</pre>

</details>
