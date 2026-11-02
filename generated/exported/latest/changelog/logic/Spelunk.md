# Spelunk

1.24 → 1.25. *2 changed.*

### `SpelunkingEfficiency`

- **Removed** Talent 1, 237 (PIT O' PAGES), as a multiplier, floored at 1
  <br>`* max(1, Talent(1, 237 = PIT O' PAGES))`
- **Added** getbonus2(1, 237, -1), as a multiplier, floored at 1
  <br>`* max(1, getbonus2(1, 237, -1))`

<details><summary>the whole rule</summary>

<pre>
return (
    10
    + Spelunk(&quot;ChapterBonus&quot;, 0, 0)
    + Spelunk(&quot;ChapterBonus&quot;, 1, 0)
)
    * max(1, 1 + (SkillStats(&quot;AllEfficiencies&quot;) - 1) / 20)
    * (1 + 30 * RiftStuff(&quot;RiftSkillBonus,18&quot;, 1) / 100)
    * (1 + Spelunk(&quot;ShopUpgBonus&quot;, 56, 0) / 100)
    * (1 + Spelunk(&quot;ChapterBonus&quot;, 0, 1) / 100)
    * max(1, <i>getbonus2</i>(1, 237<i>, -1</i>))
    * (
        1
        + (
            StampBonus(&quot;spelunkeff&quot;)
            + CardBonus(98 = +{% Spelunking Efficiency)
            + cache.DNSM.AlchVials[&quot;7spelunkeff&quot;]
            + cache.DNSM.AlchBubbles.A11
        ) / 100
    )
</pre>

</details>

### `SpelunkingSpeed`

- **Removed** Talent 2, 237 (PIT O' PAGES), additive
  <br>`+ Talent(2, 237 = PIT O' PAGES)`
- **Added** getbonus2(2, 237, -1), additive
  <br>`+ getbonus2(2, 237, -1)`

<details><summary>the whole rule</summary>

<pre>
return max(
    2, 40
    / (
        1
        + (
            Talent(1, 637 = ACTION FRENZY)
            + EtcBonus(&quot;61&quot; = % ALL SKILL SPEED)
            + round(MainframeBonus(112) / 20)
            + cache.DNSM.AlchVials[&quot;7spelunkspd&quot;]
            + Spelunk(&quot;ChapterBonus&quot;, 0, 2)
            + <i>getbonus2</i>(2, 237<i>, -1</i>)
        ) / 100
    )
)
</pre>

</details>
