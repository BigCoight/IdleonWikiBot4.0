# Windwalker

1.22 → 1.23. *1 changed.*

### `TempestMedallionDropChance`

- **Retuned** `+{%  ->  }x`

<details><summary>the whole rule</summary>

<pre>
return Windwalker(&quot;TempestAllDropBonus&quot;, 0, 0)
    * (1 / (5000 * pow(1 + floor(save.CurrentMap / 50), 3)))
    * (
        1
        + (
            Windwalker(&quot;CompassBonus&quot;, 107, 0)
            + Windwalker(&quot;CompassBonus&quot;, 72, 0)
        ) / 100
    )
    * (1 + ArcadeBonus(48 = <i>}x</i> Medallion Chance) / 100)
</pre>

</details>
