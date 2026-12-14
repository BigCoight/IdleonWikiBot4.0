# ArbitraryCode

1.25 → 1.26. *1 changed.*

### `MiningProwess`

- **Added** a case: when `str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" ")`, `-0.17` instead
  <br>`if str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" ") then`

<details><summary>the whole rule</summary>

<pre>
return <b>if str(save.CurrentMap) in &quot;3 25 33 34 35 44 45&quot;.split(&quot; &quot;) then -0.17</b>
    <b>else</b> cache.DNSM.BoxRewards.MinProw / 100 * 0.1
    / (
        cache.DNSM.BoxRewards.MinProw / 100 + 10
    ) + cache.DNSM.ProwessALL
</pre>

</details>
