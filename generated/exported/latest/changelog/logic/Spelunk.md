# Spelunk

1.20d → 1.21. *4 changed.*

### `AmberDropChance`

- **Retuned** a constant, 19 becomes 9
  <br>`19  ->  9`

<details><summary>the whole rule</summary>

<pre>
return min(
    0.8, 1
    / (1 + <i>9</i> * Spelunk(&quot;ShopUpgBonus&quot;, 67, 0))
    * (
        (
            Spelunk(&quot;ShopUpgBonus&quot;, 7, 0)
            + Spelunk(&quot;ShopUpgBonus&quot;, 52, 0)
        ) / 100
    )
)
</pre>

</details>

### `AmberGain`

- **Retuned** a constant, 24 becomes 14
  <br>`24  ->  14`

<details><summary>the whole rule</summary>

<pre>
… 7 unchanged lines
    cache.DNSM.SpelunkyDNamb2 = 10 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][12]
return (1 + cache.DNSM.SpelunkyDNamb / 100)
    * (1 + cache.DNSM.SpelunkyDNamb2 / 100)
    * (1 + <i>14</i> * Spelunk(&quot;ShopUpgBonus&quot;, 67, 0))
    * (1 + ArcadeBonus(55 = +{% Spelunking Amber) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 28, 0) / 100)
    * (
… 53 unchanged lines
</pre>

</details>

### `POW_multi`

- **Added** save.Tasks[2][6][0], as a percentage bonus
  <br>`* (1 + 15 * save.Tasks[2][6][0] / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + Summoning(&quot;WinBonus&quot;, 27, 0) / 100)
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 20, 0) / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 6, 0) / 100)
    <b>* (1 + 15 * save.Tasks[2][6][0] / 100)</b>
    * max(1, pow(2, save.GemItemsPurchased[43]))
    * (
        max(1, Spelunk(&quot;ChapterBonus&quot;, 1, 2))
… 40 unchanged lines
</pre>

</details>

### `StaminaMax`

- **Added** save.Tasks[2][6][2], additive, 20 per unit
  <br>`+ 20 * save.Tasks[2][6][2]`
- **Added** Companions 148 (Glowfish), additive, 10 per unit
  <br>`+ 10 * Companions(148 = Glowfish)`
- **Added** Companions 148 (Glowfish), as a percentage bonus
  <br>`* (1 + Companions(148 = Glowfish) / 100)`

<details><summary>the whole rule</summary>

<pre>
if t &gt;= len(save.GetPlayersUsernames):
    cache.DNSM.SpelunkyDN = 25
else:
    if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
        temp = max(0, save.Lv0[19])
    else:
        temp = max(
            0,
            save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[19]
        )
    cache.DNSM.SpelunkyDN = temp
return floor(
    Spelunk(&quot;ShopUpgBonus&quot;, 61, 0)
    + (
        <i>20</i>
        <i>* save.Tasks[2][6][2]</i> + <i>10</i>
        <i>* Companions</i>(<i>148 = Glowfish</i>)<s>* floor(cache.DNSM.SpelunkyDN / 10)</s>
        <s>+ Spelunk(&quot;ChapterBonus&quot;, 2, 0)</s>
        <s>+ 15 * RiftStuff(&quot;RiftSkillBonus,18&quot;, 3)</s>
        <s>+ Spelunk(&quot;ShopUpgBonus&quot;, 5, 0)</s>
        <s>+ Spelunk(&quot;ChapterBonus&quot;, 3, 0)</s>
        <s>+ getbonus2(1, 236, -1)</s>
    )
    <b>+ (14 + (cache.DNSM.SpelunkyDN + (Spelunk(&quot;ShopUpgBonus&quot;, 4, 0) * floor(cache.DNSM.SpelunkyDN / 10) + (Spelunk(&quot;ChapterBonus&quot;, 2, 0) + (15 * RiftStuff(&quot;RiftSkillBonus,18&quot;, 3) + (Spelunk(&quot;ShopUpgBonus&quot;, 5, 0) + (Spelunk(&quot;ChapterBonus&quot;, 3, 0) + getbonus2(1, 236, -1))))))))</b> * (1 + Spelunk(&quot;BigFishBonuses&quot;, 1, 0) / 100) <b>* (1 + Companions(148 = Glowfish) / 100)</b>
)
</pre>

</details>
