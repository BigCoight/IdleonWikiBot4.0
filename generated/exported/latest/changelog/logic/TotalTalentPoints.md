# TotalTalentPoints

1.21 → 1.22. *1 changed.*

### `TotalTalentPoints`

- **Added** JellyOperation("RoG_BonusQTY", 6, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 6, 0)`
- **Added** JellyOperation("RoG_BonusQTY", 59, 0), additive
  <br>`+ JellyOperation("RoG_BonusQTY", 59, 0)`

<details><summary>the whole rule</summary>

<pre>
… 69 unchanged lines
    cache.DNSM.TalentDL2.push(floor(max(0, 3 * min(save.Lv0[0] - 89, 100) + max(0, 2 * (save.Lv0[0] - 189)) + (cache.DNSM.TalentDL[2] + (cache.DNSM.TalentDLbonus[3] + (StampBonus(&quot;Talent4&quot;) + (FlurboShop(1 = Average Keychain) + (floor(save.Lv0[14] / 2) + (cache.DNSM.AlchVials.Tab4Pts + (3 * save.Tasks[2][4][0] + (10 * AchieveStatus(292 = Glory To Nobisect) + (10 * AchieveStatus(295 = POiNG Champion) + (10 * AchieveStatus(239 = The True King) + (15 * AchieveStatus(240 = The True Pirate) + (12 * AchieveStatus(241 = The True Emperor) + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 13, -1) + Companions(20 = Flying Worm)))))))))))))) - e[3])))
if save.CharacterClass == 12
    or save.CharacterClass == 16:
    cache.DNSM.TalentDL2.push(floor(max(0, 1 + (Thingies(&quot;OrbletMarketBonus&quot;, 2, 0) + (Spelunk(&quot;ShopUpgBonus&quot;, 62, 0) + (50 * Spelunk(&quot;DoWeHaveLoreN1&quot;, 9, 0) + (5 * save.Tasks[2][5][0] + (Summoning(&quot;GrimoireUpgBonus&quot;, 45, 0) + (Windwalker(&quot;CompassBonus&quot;, 46, 0) + (Companions(20 = Flying Worm) + (RoyalG(&quot;ArmoryUpgBonus&quot;, 46, 0) + (RoyalG(&quot;ArmoryUpgBonus&quot;, 47, 0) + (RoyalG(&quot;ArmoryUpgBonus&quot;, 48, 0) + <b>(</b>RoyalG(&quot;ArmoryUpgBonus&quot;, 49, 0<b>) + (JellyOperation(&quot;RoG_BonusQTY&quot;, 6, 0) + JellyOperation(&quot;RoG_BonusQTY&quot;, 59, 0))</b>))))))))))) - e[4])))
else:
    cache.DNSM.TalentDL2.push(floor(max(0, 3 * (save.Lv0[0] - 249) + (cache.DNSM.TalentDL[2] + (cache.DNSM.TalentDLbonus[4] + (StampBonus(&quot;Talent5&quot;) + (FlurboShop(1 = Average Keychain) + (5 * save.Tasks[2][5][0] + (Summoning(&quot;GrimoireUpgBonus&quot;, 45, 0) + (Windwalker(&quot;CompassBonus&quot;, 46, 0) + Companions(20 = Flying Worm)))))))) - e[4])))
cache.DNSM.TalentDL2.push(floor(save.Lv0[0] - 1 + (cache.DNSM.TalentDL[0] + Talent(1, 8 = STAR PLAYER) + (cache.DNSM.TalentDLbonus[5] + cache.DNSM.FamBonusQTYs[64] + (Talent(1, 622 = STONKS!) + (StampBonus(&quot;TalentS&quot;) + (Talent(1, 17 = SUPERNOVA PLAYER) + (floor(GuildBonuses(11 = Star Dazzle)) + (FlurboShop(1 = Average Keychain) + (min(5 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w4b2&quot;), 50) + (min(15 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;Boss2C&quot;), 100) + min(4 * RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;fallEvent1&quot;), 100)) + (Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 9, 0) + (10 * AchieveStatus(212 = Bottle Capital) + (20 * AchieveStatus(289 = Artifact Jones) + (20 * AchieveStatus(305 = Utter DISRESPECT) + (Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 14, -1) + (GetBribeBonus(&quot;32&quot; = Star Scraper) + (100 * RandomEvent(&quot;FractalIslandBonus&quot;, 5, 999) + (Summoning(&quot;VaultUpgBonus&quot;, 53, 0) + Companions(20 = Flying Worm))))))))))))))))) - e[5]))
return cache.DNSM.TalentDL2
</pre>

</details>
