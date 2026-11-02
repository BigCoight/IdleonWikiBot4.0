# ResearchStuff

1.24 → 1.25. *4 changed.*

### `Grid_PTSearned`

- **Added** RiftStuff("RiftSkillBonus,19", 2), additive
  <br>`+ RiftStuff("RiftSkillBonus,19", 2)`
- **Added** RiftStuff("RiftSkillBonus,19", 4), additive
  <br>`+ RiftStuff("RiftSkillBonus,19", 4)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    save.Lv0[20]
    + 10 * Companions(153 = Rift Stalker)
    + 5 * CompLV2(153)
    + (
        SushiStuff(&quot;RoG_BonusQTY&quot;, 3, 0)
        + SushiStuff(&quot;RoG_BonusQTY&quot;, 13, 0)
        + min(10, round(save.Sailing[3][37]))
        + save.Tasks[2][6][3]
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 4, 0)
        + JellyOperation(&quot;RoG_BonusQTY&quot;, 57, 0)
        + 5 * Thingies(&quot;Have_ban_k&quot;, 0, 0)
        + Summoning(&quot;EventShopOwned&quot;, 64, 0)
        <b>+ RiftStuff(&quot;RiftSkillBonus,19&quot;, 2)</b>
        <b>+ RiftStuff(&quot;RiftSkillBonus,19&quot;, 4)</b>
    )
    + floor(save.Lv0[20] / 10) * round(1 + (min(1, floor(save.Lv0[20] / 60)) + ResearchStuff(&quot;Grid_Bonus&quot;, 50, 1)))
)
</pre>

</details>

### `MaxRoll`

- **Added** RiftStuff("RiftSkillBonus,19", 6), additive
  <br>`+ RiftStuff("RiftSkillBonus,19", 6)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    100
    + ResearchStuff(&quot;Grid_Bonus&quot;, 51, 1)
    + SushiStuff(&quot;RoG_BonusQTY&quot;, 30, 0)
    + JellyOperation(&quot;RoG_BonusQTY&quot;, 12, 0)
    <b>+ RiftStuff(&quot;RiftSkillBonus,19&quot;, 6)</b>
)
</pre>

</details>

### `MinRoll`

- **Added** RiftStuff("RiftSkillBonus,19", 1), additive
  <br>`+ RiftStuff("RiftSkillBonus,19", 1)`

<details><summary>the whole rule</summary>

<pre>
return floor(
    1
    + min(
        save.OptionsListAccount[514]
        * ResearchStuff(&quot;Grid_Bonus&quot;, 31, 1),
        ResearchStuff(&quot;Grid_Bonus&quot;, 31, 2)
    )
    <b>+ RiftStuff(&quot;RiftSkillBonus,19&quot;, 1)</b>
)
</pre>

</details>

### `ResearchEXPmulti`

- **Added** RiftStuff("RiftSkillBonus,19", 0), additive, 10 per unit
  <br>`+ 10 * RiftStuff("RiftSkillBonus,19", 0)`
- **Added** RiftStuff("RiftSkillBonus,19", 3), additive, 15 per unit
  <br>`+ 15 * RiftStuff("RiftSkillBonus,19", 3)`
- **Added** RiftStuff("RiftSkillBonus,19", 5), as a percentage bonus
  <br>`* (1 + 10 * RiftStuff("RiftSkillBonus,19", 5) / 100)`

<details><summary>the whole rule</summary>

<pre>
… 23 unchanged lines
        + Spelunk(&quot;ShopUpgBonus&quot;, 63, 0)
        + 25 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 2 = +25% RESEARCH EXP GAINS, 0)
        + 35 * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 8 = 1.50X TOTAL SPELUNKING POW, 0)
        <b>+ 10 * RiftStuff(&quot;RiftSkillBonus,19&quot;, 0)</b>
        <b>+ 15 * RiftStuff(&quot;RiftSkillBonus,19&quot;, 3)</b>
    ) / 100
)
    * (1 + ResearchStuff(&quot;Grid_Bonus&quot;, 70, 0) / 100)
    * max(1, min(15, 1 + EtcBonus(&quot;108&quot; = % RESEARCH EXP) / 100))
    * (1 + FarmingStuffs(&quot;StickerBonus&quot;, 1, 100) / 100)
    <b>* (1 + 10 * RiftStuff(&quot;RiftSkillBonus,19&quot;, 5) / 100)</b>
    * (1 + 0.25 * Thingies(&quot;ClamWorkBonus&quot;, 9, 0))
    * (1 + 3 * save.Dream[14] / 100)
    * (1 + Minehead(&quot;Button_Bonuses&quot;, 0, 0) / 100)
… 21 unchanged lines
</pre>

</details>
