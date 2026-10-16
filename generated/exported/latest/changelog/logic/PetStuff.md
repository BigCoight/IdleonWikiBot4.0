# PetStuff

1.22 → 1.23. *3 changed.*

### `PetBonusDMG`

- **Added** Breeding("SpecialzOverLVL", "0", 0, 0), as a percentage bonus
  <br>`* (1 + 10 * Breeding("SpecialzOverLVL", "0", 0, 0) / 100)`

<details><summary>the whole rule</summary>

<pre>
return (1 + Breeding(&quot;PetUpgBONUS&quot;, &quot;0&quot;, 6, 0) / 100)
    * (1 + GamingStatType(&quot;PaletteBonus&quot;, 26, 0) / 100)
    <b>* (1 + 10 * Breeding(&quot;SpecialzOverLVL&quot;, &quot;0&quot;, 0, 0) / 100)</b>
    * (1 + SushiStuff(&quot;RoG_BonusQTY&quot;, 10, 0) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials.PetDmg
            + (
                5 * AchieveStatus(222 = Barley Lost)
                + MealBonus(&quot;PetDmg&quot;)
                + save.PixelHelperActor[22].ActorEvents_548._GenINFO[118]
            )
            + cache.DNSM.StarSigns[59]
            + ArcadeBonus(30 = +{% Breed Mob DMG)
            + Summoning(&quot;VaultUpgBonus&quot;, 58, 0)
        ) / 100
    )
</pre>

</details>

### `TotalTrekkingFightPOW`

- **Added** `Breeding_value = Breeding("PetUpgBONUS", "0", 6, 0) / 100`
- **Retuned** `Breeding("PetUpgBONUS", "0", 6, 0) / 100  ->  Breeding_value, in 4 places`

<details><summary>the whole rule</summary>

<pre>
cache.DNSM.PetszzDN3 = 0
if save.Breeding[2][6] &gt; 0:
    <b>Breeding_value = Breeding(&quot;PetUpgBONUS&quot;, &quot;0&quot;, 6, 0) / 100</b>
    cache.DNSM.PetszzDN3 += PetStuff(
        &quot;Trekking&quot;, &quot;0&quot;, 0,
        Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42)
    ) * <i>Breeding_value</i>
    cache.DNSM.PetszzDN3 += PetStuff(
        &quot;Trekking&quot;, &quot;0&quot;, 1,
        Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42)
    ) * <i>Breeding_value</i>
    cache.DNSM.PetszzDN3 += PetStuff(
        &quot;Trekking&quot;, &quot;0&quot;, 2,
        Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42)
    ) * <i>Breeding_value</i>
    cache.DNSM.PetszzDN3 += PetStuff(
        &quot;Trekking&quot;, &quot;0&quot;, 3,
        Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42)
    ) * <i>Breeding_value</i>
for temp in range(4):
    if &quot;none&quot; != save.Pets[floor(temp + (27 + 4 * Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42)))]:
        cache.DNSM.PetszzDN3 += PetStuff(
            &quot;Trek_FightPower&quot;, &quot;0&quot;, temp,
            Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42)
        )
for temp in range(12):
    if save.Pets[floor(temp + (27 + 4 * max(Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42) - 1, 0)))] != -1
        and save.Pets[floor(temp + (27 + 4 * max(Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42) - 1, 0)))][1] == 10:
        cache.DNSM.PetszzDN3 = 1.5 * cache.DNSM.PetszzDN3
return cache.DNSM.PetszzDN3
</pre>

</details>

### `TotalTrekkingHR`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
… 13 unchanged lines
e = 0
while e &lt; 12:
    Breeding_value = 4 * (Breeding(&quot;TerritoryID&quot;, &quot;0&quot;, i, 42) - 1)
    <s>if</s>temp = e
    <b>e</b> +<i>= 1</i>
    <i>if temp</i> + Breeding_value &gt;= 0
        and save.Pets[floor(27 + (temp + Breeding_value))] != -1
        and save.Pets[floor(temp + (27 + Breeding_value))][1] == 18:
        r = cache.DNSM
… 34 unchanged lines
</pre>

</details>
