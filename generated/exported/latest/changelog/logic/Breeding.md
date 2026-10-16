# Breeding

1.22 → 1.23. *2 added, 4 changed.*

**New rules (2):** `PetArenaCrucBonus`, `SpecialzOverLVL`

### `BreedabilitySpdMulti`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        Breeding(&quot;PetUpgBONUS&quot;, &quot;0&quot;, 3, 0)
        + MealBonus(&quot;Breed&quot;)
        + 20 * AchieveStatus(218 = I Like This Mob)
        + cache.DNSM.StarSigns[&quot;57a&quot;]
    ) / 100
)
    * (1 + FarmingStuffs(&quot;CropSCbonus&quot;, 5, 0) / 100)
    * (1 + Holes(&quot;LampBonuses&quot;, 0, 1) / 100)
    * (1 + ArcadeBonus(49 = <i>}x</i> Breedability Rate) / 100)
</pre>

</details>

### `GeneticsPerTrashPet`

- **Added** `* (1 + (Breeding("PetArenaCrucBonus", "0", 0, 0) + (Breeding("PetArenaCrucBonus", "0", 6, 0) + (Breeding("PetArenaCrucBonus", "0", 11, 0) + Breeding("PetArenaCrucBonus", "0", 13, 0)))) / 4)`

<details><summary>the whole rule</summary>

<pre>
return floor<b>(</b>
    (randomInt(3, 5) + (randomFloat() + Holes(&quot;B_UPG&quot;, 52, 0) / 100))
    <b>* (</b>
        <b>1</b>
        <b>+ (</b>
            <b>Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 0, 0)</b>
            <b>+ Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 6, 0)</b>
            <b>+ Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 11, 0)</b>
            <b>+ Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 13, 0)</b>
        <b>) / 4</b>
    <b>)</b>
<b>)</b>
</pre>

</details>

### `ShinySpdMulti`

- **Added** Breeding("SpecialzOverLVL", "0", 0, 0), as a percentage bonus
  <br>`* (1 + 10 * Breeding("SpecialzOverLVL", "0", 0, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (
    1
    + (
        MainframeBonus(115)
        + Breeding(&quot;ShinyBonusS&quot;, &quot;Nah&quot;, 16, -1)
        + FarmingStuffs(&quot;CropSCbonus&quot;, 5, 0)
        + cache.DNSM.StarSigns[&quot;57b&quot;]
        + Breeding(&quot;PetUpgBONUS&quot;, &quot;0&quot;, 12, 0)
    ) / 100
)
    * (1 + Summoning(&quot;WinBonus&quot;, 17, 0) / 100)
    <b>* (1 + 10 * Breeding(&quot;SpecialzOverLVL&quot;, &quot;0&quot;, 0, 0) / 100)</b>
    * (1 + Holes(&quot;LampBonuses&quot;, 0, 1) / 100)
</pre>

</details>

### `SpecialPassives`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
if &quot;Lv&quot; == t:
    cache.DNSM.PetszzBrDN1 = 1
    for index in range(<b>round(</b>19 <b>+ 10 * MenagerieStuff(&quot;UnlockOwned&quot;, 11, 0))</b>):
        if save.Breeding[floor(i + 22)][floor(s)] &gt; floor((1 + pow(index + 1, 1.6)) * pow(1.7, index + 1)):
            cache.DNSM.PetszzBrDN1 = index + 2
    return cache.DNSM.PetszzBrDN1
if &quot;REQ&quot; == t:
    cache.DNSM.PetszzBrDN2 = Breeding(&quot;SpecialPassives&quot;, &quot;Lv&quot;, i, s)
    return floor(
        (1 + pow(cache.DNSM.PetszzBrDN2, 1.6))
        * pow(1.7, cache.DNSM.PetszzBrDN2)
    )
else:
    return 1
</pre>

</details>
