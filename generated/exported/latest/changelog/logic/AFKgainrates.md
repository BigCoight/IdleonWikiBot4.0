# AFKgainrates

1.22 → 1.23. *9 changed.*

### `Catching`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Talent(1, 298 = SUNSET ON THE HIVES)
        + TrappingStuffs(&quot;TrapMGbonus&quot;, 8)
        + cache.DNSM.BoxRewards.CatchAFK
        + Talent(1, 621 = TICK TOCK)
        + cache.DNSM.AFKgainzzALL
        + CardBonus(41 = +{% Catching Away Gains)
        + cache.DNSM.StarSigns.SkillAFK
        + GetBribeBonus(&quot;24&quot; = AFKeylogging)
        + cache.DNSM.AlchBubbles.CatchinAFK
        + EtcBonus(&quot;97&quot; = % CATCH AFK GAIN)
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Choppin`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Talent(1, 449 = ACTIVE AFK&#x27;ER)
        + cache.DNSM.BoxRewards.ChopAFK
        + TrappingStuffs(&quot;TrapMGbonus&quot;, 8)
        + Talent(1, 621 = TICK TOCK)
        + cache.DNSM.AFKgainzzALL
        + CardBonus(36 = +{% Choppin Away Gains)
        + cache.DNSM.StarSigns.SkillAFK
        + GetBribeBonus(&quot;24&quot; = AFKeylogging)
        + cache.DNSM.AlchBubbles.ChoppinAFK
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Cooking`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Talent(1, 89 = IDLE SKILLING)
        + Talent(1, 621 = TICK TOCK)
        + cache.DNSM.AFKgainzzALL
        + TrappingStuffs(&quot;TrapMGbonus&quot;, 8)
        + cache.DNSM.StarSigns.SkillAFK
        + GetBribeBonus(&quot;24&quot; = AFKeylogging)
        + Talent(1, 147 = WAITING TO COOL)
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Fighting`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.4
    + (
        cache.DNSM.FamBonusQTYs[8]
… 17 unchanged lines
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>if</i> save.CurrentMap == 306<i>:</i>
    <i>cache.DNSM.AFKgainzzDNz</i> = 0.2
        * (
            0.4
            + (
… 18 unchanged lines
            ) / 100
        )
        * cache.DNSM.AFKgainzzALLmulti
<i>if</i> save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17<i>:</i>
    <i>cache.DNSM.AFKgainzzDNz</i> = Holes2(&quot;Cglunko_AFKgains&quot;, 0, 0)
        * (1 + 30 * min(1, save.BundlesReceived.bun_u) / 100)
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Fishing`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Talent(1, 89 = IDLE SKILLING)
        + Talent(1, 118 = CATCHING SOME ZZZ&#x27;S)
        + TrappingStuffs(&quot;TrapMGbonus&quot;, 8)
        + cache.DNSM.BoxRewards.FishAFK
        + Talent(1, 621 = TICK TOCK)
        + cache.DNSM.AFKgainzzALL
        + CardBonus(39 = +{% Fishing Away Gains)
        + cache.DNSM.StarSigns.SkillAFK
        + GetBribeBonus(&quot;24&quot; = AFKeylogging)
        + cache.DNSM.AlchBubbles.MinFshAFK
        + EtcBonus(&quot;64&quot; = % FISH AFK GAIN)
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Laboratory`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Talent(1, 621 = TICK TOCK)
        + cache.DNSM.AFKgainzzALL
        + TrappingStuffs(&quot;TrapMGbonus&quot;, 8)
        + cache.DNSM.StarSigns.SkillAFK
        + GetBribeBonus(&quot;24&quot; = AFKeylogging)
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Mining`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Talent(1, 89 = IDLE SKILLING)
        + cache.DNSM.BoxRewards.MinAFK
        + TrappingStuffs(&quot;TrapMGbonus&quot;, 8)
        + Talent(1, 621 = TICK TOCK)
        + cache.DNSM.AFKgainzzALL
        + CardBonus(33 = +{% Mining Away Gains)
        + cache.DNSM.StarSigns.SkillAFK
        + GetBribeBonus(&quot;24&quot; = AFKeylogging)
        + cache.DNSM.AlchBubbles.MinFshAFK
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>

### `Research`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = <s>i, max(0.01, cache.DNSM.AFKgainzzDNz)</s>min(
    1, 0.01
    + (
        Companions(28 = RIP Tide)
        + <s>(</s>Holes(&quot;GambitBonuses&quot;, 15, 0)
        + <s>(</s>Minehead(&quot;BonusQTY&quot;, 1, 0)
        + <s>(</s>Minehead(&quot;BonusQTY&quot;, 10, 0)
        + <s>(</s>ResearchStuff(&quot;Grid_Bonus&quot;, 71, 0)
        + <s>(</s>ResearchStuff(&quot;Grid_Bonus&quot;, 111, 0)
        + <s>(</s>min(6, round(save.Sailing[3][36]))
        + <s>(</s>min(RunCodeOfTypeXforThingY(&quot;CardLv&quot;, &quot;w7b11&quot;), 10)
        + <s>(</s>20 * Companions(153 = Rift Stalker)
        + 10 * CompLV2(153)
        + <s>(</s>2 * save.GemItemsPurchased[45]
        + <s>(</s>SushiStuff(&quot;RoG_BonusQTY&quot;, 4, 0)
        + SushiStuff(&quot;RoG_BonusQTY&quot;, 24, 0)
    ) <s>))))))))))</s>/ 100
)
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)
</pre>

</details>

### `Spelunking`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<i>cache.DNSM.AFKgainzzDNz</i> = (
    0.5
    + (
        Spelunk(&quot;BigFishBonuses&quot;, 2, 0)
        + Companions(28 = RIP Tide)
        + CardBonus(99 = +{% Spelunking AFK Gain)
        + cache.DNSM.AlchVials[&quot;7skillw7afk&quot;]
    ) / 100
    + Spelunk(&quot;SpelunkingAFKgains_PCTofALL&quot;, 0, 0) / 100 * ((Talent(1, 621 = TICK TOCK) + (cache.DNSM.AFKgainzzALL + (TrappingStuffs(&quot;TrapMGbonus&quot;, 8) + (cache.DNSM.StarSigns.SkillAFK + GetBribeBonus(&quot;24&quot; = AFKeylogging))))) / 100)
)
    * cache.DNSM.AFKgainzzALLmulti
<i>return</i> max(0.01, cache.DNSM.AFKgainzzDNz)<s>)</s>
</pre>

</details>
