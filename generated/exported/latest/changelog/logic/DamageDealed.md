# DamageDealed

1.25 → 1.26. *1 changed.*

### `Max`

- **Added** Stuff2("ResFund_BonTOT", 4, 0), additive
  <br>`+ Stuff2("ResFund_BonTOT", 4, 0)`
- **Added** Stuff2("ResFund_BonTOT", 4, 1), additive
  <br>`+ Stuff2("ResFund_BonTOT", 4, 1)`
- **Added** `* max(1, CritDamage / 5)`

<details><summary>the whole rule</summary>

<pre>
… 49 unchanged lines
        + Summoning(&quot;VaultUpgBonus&quot;, 0, 0)
        + Summoning(&quot;VaultUpgBonus&quot;, 20, 0) * Summoning(&quot;VaultKillzTotal&quot;, 5, 0)
    )
    cache.DNSM.DamageDealtLIST[0] += (StampBonus(&quot;BaseDmg&quot;) + EtcBonus(&quot;16&quot; = BASE DAMAGE) + ArbitraryCode(&quot;StatueBonusGiven0&quot;) + (cache.DNSM.BoxRewards.basedmg + (cache.DNSM.AlchBubbles.bdmgHP * getLOG(max(PlayerHPmax() - 250, 1)) + cache.DNSM.AlchBubbles.bdmgSPD * (Log2(max(PlayerSpeedBonus() - 0.1, 0)) / 0.25) + (cache.DNSM.AlchBubbles.bdmgMP * getLOG(max(PlayerMPmax() - 150, 1)) + (CardBonus(4 = +{ Base Damage) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 4, 0) + <b>(</b>RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;fallEvent2&quot;) <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 4, 0)</b>)))))))<b>)</b>
    if cache.DNSM.DamageDealtLIST[0] &gt; 4000:
        cache.DNSM.DamageDealtLIST[0] = 4000 + max(pow(cache.DNSM.DamageDealtLIST[0] - 4000, 0.91), 0)
        if cache.DNSM.DamageDealtLIST[0] &gt; 15000:
… 77 unchanged lines
                    &quot;Bonus_Minor&quot;,
                    save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 7
                )
                <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 4, 1)</b>
            ) / 100
        )
        * GoldFoodBonuses(&quot;Damage&quot;)
… 187 unchanged lines
        * (1 + EtcBonus(&quot;104&quot; = % BIGGER DAMAGE) / 100)
        * (1 + Summoning(&quot;VotingBonusz&quot;, 1, 0) / 100)
        * (1 + Holes2(&quot;Fountain_BonTOT&quot;, 1, 16) / 100)
        <b>* max(1, CritDamage() / 5)</b>
        * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 49, 0) / 100)
        * (1 + 0.1 * GamingStatType(&quot;SuperBitType&quot;, 64, 0))
        * (1 + 10 * floor((96 + save.OptionsListAccount[232]) / 100) / 100)
… 34 unchanged lines
</pre>

</details>
