# ExpMulti

1.22 → 1.23. *1 changed.*

### `ExpMulti`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 77 unchanged lines
            * (1 + Companions(33 = Chippy))
            * (1 + 4 * Companions(160 = Glunko The Massive))
            * (1 + Companions(32 = Whale))
            <b>* (1 + 20 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 15, 0))</b>
            <b>* (1 + MenagerieStuff(&quot;BoostQTY&quot;, 23, 0) / 100)</b>
            * (1 + 0.4 * Companions(168 = Crystal Glunko))
            * (1 + Companions(34 = Bunny))
            * (1 + Companions(145 = Eggroll))
… 49 unchanged lines
            pow(1.03, len(save.Spelunk[6]))
            * GamingStatType(&quot;SuperBitType&quot;, 24, 0)
            * (1 + Summoning2(&quot;MeritocBonusz&quot;, 27, 0) / 100)
            <s>* (1 + max(0, 5 * (save.OptionsListAccount[464] - 8)) / 100)</s>
        )
    t = cache.DNSM
    t.ExpGainLUK6 = 2
… 94 unchanged lines
</pre>

</details>
