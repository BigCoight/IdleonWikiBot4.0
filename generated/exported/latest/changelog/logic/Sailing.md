# Sailing

1.22 → 1.23. *4 added, 6 changed.*

**New rules (4):** `CaptainEXPmulti`, `LootMulti`, `VerisimilitudeChances`, `VerisimilitudeUnlocked`

### `ArtifactBonus`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 9 unchanged lines
        return CustomLists.ArtifactInfo[floor(t)][12]
    elif Sailing_entry == 6:
        return CustomLists.ArtifactInfo[floor(t)][14]
    <b>elif Sailing_entry == 7:</b>
        <b>return CustomLists.ArtifactInfo[floor(t)][16]</b>
    else:
        return 0
if t == -1:
… 62 unchanged lines
        elif &quot;The_artifact&#x27;s_main_bonus_is_sixtupled!&quot; == CustomLists.ArtifactInfo[index][13]
            and Sailing_entry == 6:
            cache.DNSM.SailzArtiBonusL[index] = 6 * cache.DNSM.SailzArtiBonusL[index]
        <b>elif &quot;The_artifact&#x27;s_main_bonus_is_seventupled!&quot; == CustomLists.ArtifactInfo[index][13]</b>
            <b>and Sailing_entry == 7:</b>
            <b>cache.DNSM.SailzArtiBonusL[index] = 7 * cache.DNSM.SailzArtiBonusL[index]</b>
if t == 25
    and save.Sailing[3][25] != 0:
    cache.DNSM.SailzArtiBonusL[25] = CustomLists.ArtifactInfo[25 = ArtifactBonus][3]
… 19 unchanged lines
    if &quot;The_artifact&#x27;s_main_bonus_is_sixtupled!&quot; == CustomLists.ArtifactInfo[25 = ArtifactBonus][13]
        and save.Sailing[3][25] == 6:
        cache.DNSM.SailzArtiBonusL[25] = 6 * cache.DNSM.SailzArtiBonusL[25]
    <b>if &quot;The_artifact&#x27;s_main_bonus_is_seventupled!&quot; == CustomLists.ArtifactInfo[25 = ArtifactBonus][13]</b>
        <b>and save.Sailing[3][25] == 7:</b>
        <b>cache.DNSM.SailzArtiBonusL[25] = 7 * cache.DNSM.SailzArtiBonusL[25]</b>
s = cache.DNSM
return if cache.DNSM.SailzArtiBonusL is set
    then cache.DNSM.SailzArtiBonusL[floor(max(0, t))] else 0
</pre>

</details>

### `ArtifactChance`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<b>SailChests_entry2 = save.SailChests[0][1]</b>
SailChests_entry = save.SailChests[0][2]
if len(save.SailChests) &gt; 0:
    cache.DNSM.SailzDN = 0
    for temp in range(floor(<i>SailChests_entry2</i>)):
        cache.DNSM.SailzDN += CustomLists.IslandInfobox[temp][2]
    if t == 1:
        cache.DNSM.SailzDN2 = 1
        for index in range(floor(CustomLists.IslandInfobox[floor(<i>SailChests_entry2</i>)][2])):
            if save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 0:
                cache.DNSM.SailzDN2 *= (
                    1 - SailChests_entry
                    / CustomLists.ArtifactInfo[floor(cache.DNSM.SailzDN + index)][2]
                )
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 1:
                cache.DNSM.SailzDN2 *= (1 - SailChests_entry / Sailing(&quot;AncientChances&quot;, <i>SailChests_entry2</i>, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 2
                and save.Rift[0] &gt; 29:
                cache.DNSM.SailzDN2 *= (1 - SailChests_entry / Sailing(&quot;EldritchChances&quot;, <i>SailChests_entry2</i>, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 3
                and Ninja(&quot;EmporiumBonus&quot;, 35, 0) == 1:
                cache.DNSM.SailzDN2 *= (1 - SailChests_entry / Sailing(&quot;SovereignChances&quot;, <i>SailChests_entry2</i>, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 4
                and Spelunk(&quot;OmnipotentArtifactsUnlocked&quot;, 0, 0) == 1:
                cache.DNSM.SailzDN2 *= (1 - SailChests_entry / Sailing(&quot;OmnipotentChances&quot;, <i>SailChests_entry2</i>, 0))
            elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 5
                and ResearchStuff(&quot;TranscendentArtifactsUnlocked&quot;, 0, 0) == 1:
                cache.DNSM.SailzDN2 *= (1 - SailChests_entry / Sailing(&quot;TranscendentChances&quot;, <i>SailChests_entry2</i>, 0))
            <b>elif save.Sailing[3][floor(cache.DNSM.SailzDN + index)] == 6</b>
                <b>and Sailing(&quot;VerisimilitudeUnlocked&quot;, 0, 0) == 1:</b>
                <b>cache.DNSM.SailzDN2 *= (1 - SailChests_entry / Sailing(&quot;VerisimilitudeChances&quot;, SailChests_entry2, 0))</b>
        return if cache.DNSM.SailzDN2 &gt; 1 then 100 else 100
            * min(1, 1 - cache.DNSM.SailzDN2)
    cache.DNSM.SailzDN2 = -1
    for temp in range(floor(CustomLists.IslandInfobox[floor(<i>SailChests_entry2</i>)][2])):
        if save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 0:
            if randomFloat() &lt; SailChests_entry / CustomLists.ArtifactInfo[floor(cache.DNSM.SailzDN + temp)][2]:
                save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 1
                cache.DNSM.SailzDN2 = cache.DNSM.SailzDN + temp
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 1:
            if randomFloat() &lt; SailChests_entry / Sailing(&quot;AncientChances&quot;, <i>SailChests_entry2</i>, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 2
                cache.DNSM.SailzDN2 = 100 * (cache.DNSM.SailzDN + temp)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 2
            and save.Rift[0] &gt; 29:
            if randomFloat() &lt; SailChests_entry / Sailing(&quot;EldritchChances&quot;, <i>SailChests_entry2</i>, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 3
                cache.DNSM.SailzDN2 = 10000 * (cache.DNSM.SailzDN + temp)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 3
            and Ninja(&quot;EmporiumBonus&quot;, 35, 0) == 1:
            if randomFloat() &lt; SailChests_entry / Sailing(&quot;SovereignChances&quot;, <i>SailChests_entry2</i>, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 4
                cache.DNSM.SailzDN2 = 1000000 * (cache.DNSM.SailzDN + temp)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 4
            and Spelunk(&quot;OmnipotentArtifactsUnlocked&quot;, 0, 0) == 1:
            if randomFloat() &lt; SailChests_entry / Sailing(&quot;OmnipotentChances&quot;, <i>SailChests_entry2</i>, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 5
                cache.DNSM.SailzDN2 = 100000000 * (cache.DNSM.SailzDN + temp)
                break
        elif save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 5
            and ResearchStuff(&quot;TranscendentArtifactsUnlocked&quot;, 0, 0) == 1<i>:</i>
            <i>if</i> randomFloat() &lt; SailChests_entry / Sailing(&quot;TranscendentChances&quot;, <i>SailChests_entry2</i>, 0):
                save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 6
                cache.DNSM.SailzDN2 = 10000000000 * (cache.DNSM.SailzDN + temp)
                break
        <b>elif save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] == 6</b>
            <b>and Sailing(&quot;VerisimilitudeUnlocked&quot;, 0, 0) == 1</b>
            <b>and randomFloat() &lt; SailChests_entry / Sailing(&quot;VerisimilitudeChances&quot;, SailChests_entry2, 0):</b>
            <b>save.Sailing[3][floor(cache.DNSM.SailzDN + temp)] = 7</b>
            <b>cache.DNSM.SailzDN2 = 1000000000000 * (cache.DNSM.SailzDN + temp)</b>
            <b>break</b>
    return cache.DNSM.SailzDN2
return 0
</pre>

</details>

### `BoatArtiMulti`

- **Retuned** a constant, 0 becomes 99
  <br>`0  ->  99`
- **Added** FarmingStuffs("StickerBonus", 2, 100), as a percentage bonus
  <br>`* (1 + FarmingStuffs("StickerBonus", 2, 100) / 100)`
- **Added** MenagerieStuff("NightmarinerBon", 0, 0), multiplicative
  <br>`* MenagerieStuff("NightmarinerBon", 0, 0)`
- **Added** `* max(1, Companions(56 = Magni Pufferfin) / 5)`

<details><summary>the whole rule</summary>

<pre>
… 14 unchanged lines
            + ArcadeBonus(32 = +{% Artifact Find)
            + ArcadeBonus(66 = +{% Artifact Find)
            + Holes(&quot;B_UPG&quot;, 55, 0)
            + FarmingStuffs(&quot;StickerBonus&quot;, 2, <i>99</i>)
            + ResearchStuff(&quot;Grid_Bonus&quot;, 109, 0)
            + Summoning(&quot;VaultUpgBonus&quot;, 63, 0)
        ) / 100
    )
    * (1 + cache.DNSM.StarSigns[61] / 100)
    <b>* (1 + FarmingStuffs(&quot;StickerBonus&quot;, 2, 100) / 100)</b>
    <b>* MenagerieStuff(&quot;NightmarinerBon&quot;, 0, 0)</b>
    * max(
        1,
        min(2, 1 + 2 * Companions(154 = Glimbo))
… 13 unchanged lines
    * (1 + Ninja(&quot;PristineBon&quot;, 2, 0) / 100)
    * (1 + Summoning(&quot;VotingBonusz&quot;, 20, 0) / 100)
    * (1 + Companions(43 = Litterfish))
    <b>* max(1, Companions(56 = Magni Pufferfin) / 5)</b>
    * (1 + Holes(&quot;MonumentROGbonuses&quot;, 1, 2) / 100)
    * (1 + FarmingStuffs(&quot;ExoticBonusQTY&quot;, 45, 0) / 100)
    * (1 + GamingStatType(&quot;PaletteBonus&quot;, 5, 0) / 100)
… 6 unchanged lines
</pre>

</details>

### `BoatFrame`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
cache.DNSM.SailzDN = save.Boats[floor(t)][3] + save.Boats[floor(t)][5]
if cache.DNSM.SailzDN &lt; 25:
    return 0
elif cache.DNSM.SailzDN &lt; 50:
    return 1
elif cache.DNSM.SailzDN &lt; 100:
    return 2
elif cache.DNSM.SailzDN &lt; 200:
    return 3
elif cache.DNSM.SailzDN &lt; 300:
    return 4
elif cache.DNSM.SailzDN &lt; 400
    or ResearchStuff(&quot;Grid_Bonus&quot;, 105, 1) == 0:
    return 5
<b>elif cache.DNSM.SailzDN &lt; 600</b>
    <b>or MenagerieStuff(&quot;UnlockOwned&quot;, 13, 0) == 0:</b>
    <b>return 6</b>
else:
    return <i>7</i>
</pre>

</details>

### `BoatValue`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
Boats_entry = save.Boats[floor(t)][3]
return if i == 6 then (5 + (2 + pow(floor((Boats_entry + 1) / 8), 2)) * (Boats_entry + 1))
    * (
        1
        <s>+ (</s>
            <s>Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 21, 0)</s>
        + CaptBonusCalc(
            1,
            save.Boats[floor(t)][0]
            <s>)</s>
            <s>+ Sailing(&quot;ArtifactBonus&quot;, 5, 0)</s>
            <s>+ 25 * min(30, save.NONdummies[60])</s>
            <s>+ ArcadeBonus(33 = +{% Sailing Loot)</s>
            <s>+ Summoning(&quot;VaultUpgBonus&quot;, 67, 0)</s>
        ) / 100
    )
    <s>* (1 + getbonus2(1, 325, -1) / 100)</s>
    * Sailing(&quot;DaveyJonesBonus&quot;, t, 0)
    * <b>Sailing</b>(<i>&quot;LootMulti&quot;</i>, 0, <i>0</i>) else (5 + (2 + pow(floor(Boats_entry / 8), 2)) * Boats_entry)
    * (
        1
        <s>+ (</s>
            <s>Labb(&quot;SigilBonus&quot;, &quot;Blank&quot;, 21, 0)</s>
        + CaptBonusCalc(
            1,
            save.Boats[floor(t)][0]
            <s>)</s>
            <s>+ Sailing(&quot;ArtifactBonus&quot;, 5, 0)</s>
            <s>+ 25 * min(30, save.NONdummies[60])</s>
            <s>+ ArcadeBonus(33 = +{% Sailing Loot)</s>
            <s>+ Summoning(&quot;VaultUpgBonus&quot;, 67, 0)</s>
        ) / 100
    )
    <s>* (1 + getbonus2(1, 325, -1) / 100)</s>
    * Sailing(&quot;DaveyJonesBonus&quot;, t, 0)
    * <b>Sailing</b>(<i>&quot;LootMulti&quot;</i>, <i>0</i>, 0)<s>/ 100)</s>
    <s>* (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 57, 0) / 100)</s>
    <s>* (1 + Holes2(&quot;Fountain_BonTOT&quot;, 0, 17) / 100)</s>
</pre>

</details>

### `CaptainEXPgain`

- **Retuned** `"DaveyJonesBonus"  ->  "CaptainEXPmulti"`
- **Removed** Summoning("VotingBonusz", 24, 0), as a percentage bonus
  <br>`* (1 + Summoning("VotingBonusz", 24, 0) / 100)`
- **Removed** SushiStuff("RoG_BonusQTY", 45, 0), as a percentage bonus
  <br>`* (1 + SushiStuff("RoG_BonusQTY", 45, 0) / 100)`
- **Removed** `* (1 + (getbonus2(1, 327, -1) + (20 * AchieveStatus(301 = True Naval Captain) + (3 * AchieveStatus(310 = Grand Captain) + (Breeding("ShinyBonusS", "Nah", 17, -1) + Summoning("VaultUpgBonus", 75, 0))))) / 100)`

<details><summary>the whole rule</summary>

<pre>
return CustomLists.IslandInfo[floor(t)][8]
    * Sailing(<i>&quot;CaptainEXPmulti&quot;</i>, 0, 0)<s>* (1 + Summoning(&quot;VotingBonusz&quot;, 24, 0) / 100)</s>
    <s>* (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 45, 0) / 100)</s>
    <s>* (</s>
        <s>1</s>
        <s>+ (</s>
            <s>getbonus2(1, 327, -1)</s>
            <s>+ 20 * AchieveStatus(301 = True Naval Captain)</s>
            <s>+ 3 * AchieveStatus(310 = Grand Captain)</s>
            <s>+ Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 17, -1)</s>
            <s>+ Summoning(&quot;VaultUpgBonus&quot;, 75, 0)</s>
        <s>) / 100</s>
    <s>)</s>
</pre>

</details>
