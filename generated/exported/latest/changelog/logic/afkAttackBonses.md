# afkAttackBonses

1.22 → 1.23. *1 changed.*

### `afkAttackBonses`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 8 unchanged lines
                and &quot;null&quot; != save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp]:
                o = save.AttackMoveGET
                m = str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])])
                if t == o[m].AFKactivity<i>:</i>
                    o = save.AttackMoveGET
                    <s>,</s>m = str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(cache.DNSM.SuffixDN1)][temp])])
                    <i>if</i> o[m][e] != 1<s>)</s>:
                        o = cache.DNSM
                        m = cache.DNSM.SuffixDN2
                        temp = m
… 34 unchanged lines
</pre>

</details>
