# Gallery

1.25 → 1.26. *1 changed.*

### `InitializeCapeBonuses`

- **Retuned** `cache.DNSM.PremHatBonTOT  ->  cache.DNSM.CapeVineBonTOT`

<details><summary>the whole rule</summary>

<pre>
… 33 unchanged lines
        for o in range(len(str(cache.DNSM.GalleryDT).split(&quot;,&quot;))):
            temp = cache.DNSM.CapeVineBonTOT
            n = str(str(cache.DNSM.GalleryDT).split(&quot;,&quot;)[o])
            s = <i>cache.DNSM.CapeVineBonTOT</i>
            d = str(str(cache.DNSM.GalleryDT).split(&quot;,&quot;)[o])
            d = s[d]
            u = Gallery(
… 8 unchanged lines
</pre>

</details>
