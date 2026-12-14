# AFKgainrates

1.25 → 1.26. *1 changed.*

### `Mining`

- **Added** Stuff2("ResFund_BonTOT", 0, 7), additive, in `cache.DNSM.AFKgainzzDNz`; `Stuff2.ResFund_BonTOT` is new in this patch: `if cache.DNSM.ResFund_TOT is not set or t == -1: cache.DNSM.ResFund_TOT = [] temp = [] cache.DNSM.ResFund_TOTcomp = temp cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) cache.DNSM.ResFund_TOTcomp.push(0) for r in range(5): cache.DNSM.ResFund_TOT.push([]) cache.DNSM.ResFnd_DN = r s = 0 while s < len(CustomLists.ResourceFundInfo[floor(cache.DNSM.ResFnd_DN)]): s += 1 cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)].push(0) for r in range(5): cache.DNSM.ResFnd_DN = r for index in range(len(save.ResFund[floor(cache.DNSM.ResFnd_DN)])): if save.ResFund[floor(cache.DNSM.ResFnd_DN)][index] == 1: cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)][floor(CustomLists.ResourceFund[floor(cache.DNSM.ResFnd_DN)][index][3])] += Stuff2("ResFund_Bonuses", cache.DNSM.ResFnd_DN, index) cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] = round(cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] + 1) return if t == -1 then 0 else cache.DNSM.ResFund_TOT[floor(t)][floor(i)]`
  <br>`+ Stuff2("ResFund_BonTOT", 0, 7)`
- **Added** EtcBonus "111" (% MINING AFK GAIN), additive, in `cache.DNSM.AFKgainzzDNz`
  <br>`+ EtcBonus("111" =% MINING AFK GAIN)`
- **Added** DailyGifts("BonusQtyTOTAL", 0, 3), additive, in `cache.DNSM.AFKgainzzDNz`; `DailyGifts.BonusQtyTOTAL` is new in this patch: `return save.DailyGifts[0][floor(4 * t + i)] + DailyGifts("BonusQtyBase", t, i)`
  <br>`+ DailyGifts("BonusQtyTOTAL", 0, 3)`
- **Added** a branch for `str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" ") and cache.DNSM.AFKgainzzDNz > 1`: `cache.DNSM.AFKgainzzDNz = Stuff2("AFK_Hardmode", cache.DNSM.AFKgainzzDNz, 0)`
  <br>`cache.DNSM.AFKgainzzDNz = Stuff2("AFK_Hardmode", cache.DNSM.AFKgainzzDNz, 0)`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.AFKgainzzDNz = (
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
        <b>+ Stuff2(&quot;ResFund_BonTOT&quot;, 0, 7)</b>
        <b>+ EtcBonus(&quot;111&quot; = % MINING AFK GAIN)</b>
        <b>+ DailyGifts(&quot;BonusQtyTOTAL&quot;, 0, 3)</b>
    ) / 100
)
    * cache.DNSM.AFKgainzzALLmulti
<b>if str(save.CurrentMap) in &quot;3 25 33 34 35 44 45&quot;.split(&quot; &quot;)</b>
    <b>and cache.DNSM.AFKgainzzDNz &gt; 1:</b>
    <b>cache.DNSM.AFKgainzzDNz = Stuff2(</b>
        <b>&quot;AFK_Hardmode&quot;,</b>
        <b>cache.DNSM.AFKgainzzDNz, 0</b>
    <b>)</b>
return max(0.01, cache.DNSM.AFKgainzzDNz)
</pre>

</details>
