# Holes2

1.22 → 1.23. *2 changed.*

### `Cglunko_upgCost`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.Cglunko_upgCost</i> = (
    pow(
        CustomLists.RandoListo2[14][floor(t)],
        save.OptionsListAccount[round(630 + t)]
    )
    + save.OptionsListAccount[round(630 + t)]
)
    * (1 / (1 + Holes2(&quot;Cglunko_upgBon&quot;, 7, 0) / 100))
<i>if</i> t % 2 == 1<i>:</i>
    <i>cache.DNSM.Cglunko_upgCost</i> = 5 * cache.DNSM.Cglunko_upgCost
<i>if</i> round(save.OptionsListAccount[604]) &lt; Holes(&quot;StudyBolaiaBonuses&quot;, 17, 0)<i>:</i>
    <i>cache.DNSM.Cglunko_upgCost</i> = 0.85 * cache.DNSM.Cglunko_upgCost
<i>return</i> if cache.DNSM.Cglunko_upgCost &lt; 1000000
    then floor(max(1, cache.DNSM.Cglunko_upgCost))
    else cache.DNSM.Cglunko_upgCost
<s>)</s>
</pre>

</details>

### `FountainBar_Speed`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return if t == 0 then (1 + Holes2(&quot;Fountain_BonTOT&quot;, 0, 9) / 100)
    * (1 + ArcadeBonus(68 = <i>}x</i> Fountain Speed) / 100) else 1
</pre>

</details>
