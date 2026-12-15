# CreateDmgPixel

1.25 → 1.26. *1 changed.*

### `CreateDmgPixel`

- **Added** a cap of 6 on the result, in the branch for `not s`, the fallback, the branch for `t.ActorEvents_1._IsWorshipMob != 1`, the branch for `randomInt(0, 1000) / 10 < CritChance()`, the branch for `randomInt(0, 1000) / 10 < CritChance() - 100 and save.SkillLevels[640] > 0.5`, `save.dummyCritDmgMulti`
  <br>`min(6, CritDamage + max(2, min(6, Talent(2, 640 = MEGA CRIT) / 100)))`
- **Added** a cap of 5 on the result, in the branch for `not s`, the fallback, the branch for `t.ActorEvents_1._IsWorshipMob != 1`, the branch for `randomInt(0, 1000) / 10 < CritChance()`, the fallback, `save.dummyCritDmgMulti`
  <br>`min(5, CritDamage)`

<details><summary>the whole rule</summary>

<pre>
… 31 unchanged lines
                        if save.CurrentMap == 160:
                            ProgressStarsign(40, 100)
                        r = Engine.engine
                        save.dummyCritDmgMulti = <b>min(</b>
                            <b>6,</b>
                            CritDamage()
                            + max(2, min(6, Talent(2, 640 = MEGA CRIT) / 100)<b>)</b>
                        )
                    else:
                        r = Engine.engine
                        save.dummyCritDmgMulti = <b>min(5,</b> CritDamage()<b>)</b>
                else:
                    save.dummyCritDmgMulti = 1
            elif save.dummyCritDmgMulti == -1:
… 186 unchanged lines
</pre>

</details>
