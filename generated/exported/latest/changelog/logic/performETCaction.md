# performETCaction

1.20d → 1.21. *1 changed.*

### `MonsterRespawnTimeReset`

- **Added** `+ CustomLists.TaskShopDesc[6][1][11] * save.Tasks[2][6][1]`

<details><summary>the whole rule</summary>

<pre>
… 165 unchanged lines
                                + cache.DNSM.StarSigns.MobRespawn
                            )
                            + Spelunk(&quot;BigFishBonuses&quot;, 0, 0)
                            <b>+ CustomLists.TaskShopDesc[6][1][11] * save.Tasks[2][6][1]</b>
                        ) / 100
                    )
        elif &quot;fm_rat&quot; == g
… 55 unchanged lines
</pre>

</details>
