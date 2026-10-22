# ExpMulti

1.23b → 1.24. *1 changed.*

### `ExpMulti`

- **Retuned** a constant, 20 becomes 0.2: the factor is ×21 → ×1.2 when `Breeding("PetArenaCrucBonus", "0", 15 = 1.20 X CLASS EXP, 0)` is on, a nerf; the game's text: "1.20X CLASS EXP", which the code now matches, in the branch for `e == 0`, `t.ExpGainLUK5`
  <br>`20  ->  0.2`

<details><summary>the whole rule</summary>

<pre>
… 77 unchanged lines
            * (1 + Companions(33 = Chippy))
            * (1 + 4 * Companions(160 = Glunko The Massive))
            * (1 + Companions(32 = Whale))
            * (1 + <i>0.2</i> * Breeding(&quot;PetArenaCrucBonus&quot;, &quot;0&quot;, 15 = 1.20X CLASS EXP, 0))
            * (1 + MenagerieStuff(&quot;BoostQTY&quot;, 23, 0) / 100)
            * (1 + 0.4 * Companions(168 = Crystal Glunko))
            * (1 + Companions(34 = Bunny))
… 150 unchanged lines
</pre>

</details>
