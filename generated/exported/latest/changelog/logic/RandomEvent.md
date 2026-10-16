# RandomEvent

1.22 → 1.23. *1 changed.*

### `KillroyBonuses`

- **Retuned** `artifact - find podiums  ->  Skull Shop purchases, Artifact Find, in 2 places`
- **Retuned** `farming - evolution podiums  ->  Skull Shop purchases, Crop Evolution, in 2 places`
- **Added** `= Killroy Skull Shop purchases, Jade Gain, in 2 places`
- **Retuned** `podiums, tier 2  ->  Skull Shop purchases, Gallery`
- **Retuned** `master - class podiums  ->  Skull Shop purchases, Masterclass drops, in 2 places`
- **Retuned** `spelunking - exp podiums  ->  Skull Shop purchases, World 7 skill EXP, in 2 places`
- **Added** `Skull Shop purchases, daily, in 2 places`
- **Removed** `-reef podiums, in 2 places`
- **Retuned** `next - update podiums  ->  Skull Shop purchases, last offer, in 2 places`

<details><summary>the whole rule</summary>

<pre>
if t == 0:
    return 1 + save.OptionsListAccount[228 = Killroy <i>Skull Shop purchases, Artifact Find</i>]
        / (300 + save.OptionsListAccount[228 = Killroy <i>Skull Shop purchases, Artifact Find</i>])
elif t == 1:
    return 1 + save.OptionsListAccount[229 = Killroy <i>Skull Shop purchases, Crop Evolution</i>]
        / (300 + save.OptionsListAccount[229 = Killroy <i>Skull Shop purchases, Crop Evolution</i>]) * 9
elif t == 2:
    return 1 + save.OptionsListAccount[230 <b>= Killroy Skull Shop purchases, Jade Gain</b>]
        / (300 + save.OptionsListAccount[230 <b>= Killroy Skull Shop purchases, Jade Gain</b>]) * 2
elif t == 3:
    return save.OptionsListAccount[467 = Killroy <i>Skull Shop purchases</i>, <i>Gallery</i>]
        / (200 + save.OptionsListAccount[467 = Killroy <i>Skull Shop purchases</i>, <i>Gallery</i>]) * 10
elif t == 4:
    return 1 + save.OptionsListAccount[468 = Killroy <i>Skull Shop purchases, Masterclass drops</i>]
        / (200 + save.OptionsListAccount[468 = Killroy <i>Skull Shop purchases, Masterclass drops</i>]) * 1.3
elif t == 5:
    return 1 + save.OptionsListAccount[469 = Killroy <i>Skull Shop purchases, World 7 skill EXP</i>]
        / (150 + save.OptionsListAccount[469 = Killroy <i>Skull Shop purchases, World 7 skill EXP</i>]) * 0.8
elif t == 6:
    return save.OptionsListAccount[470 = Killroy <b>Skull Shop purchases, daily</b> coral<s>-reef podiums</s>]
        / (250 + save.OptionsListAccount[470 = Killroy <b>Skull Shop purchases, daily</b> coral<s>-reef podiums</s>]) * 25
elif t == 7:
    return 1 + save.OptionsListAccount[471 = Killroy <i>Skull Shop purchases, last offer</i>]
        / (200 + save.OptionsListAccount[471 = Killroy <i>Skull Shop purchases, last offer</i>]) * 2
else:
    return 1
</pre>

</details>
