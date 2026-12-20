# Sailing

1.26 → 1.27. *1 changed.*

### `MaxChests`

- **Retuned** a constant, 34 becomes 99
  <br>`34  ->  99`
- **Retuned** a constant, 4 becomes 12
  <br>`4  ->  12`

<details><summary>the whole rule</summary>

<pre>
return min(
    <i>99</i>,
    round(
        5
        + save.GemItemsPurchased[129]
        + min(<i>12</i>, Sailing(&quot;ArtifactBonus&quot;, 19, 0))
        + save.Tasks[2][4][2]
        + AchieveStatus(287 = Artifact Finder)
        + AchieveStatus(290 = Gilded Vessel)
    )
)
</pre>

</details>
