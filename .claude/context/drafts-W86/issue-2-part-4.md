## Dreamcatcher: the loot pile takes at most 4 more chests from it (1.23)

**What the game says.** The artifact reads `Your loot pile can hold +{ more sailing chests at once!`, with `{` its main bonus, 2 (`ArtifactInfo[19][3]`). Its forms say the main bonus is doubled, tripled, quadrupled, quintupled, sixtupled and seventupled, and the artifact code multiplies it so: 2, 4, 6, 8, 10, 12.

**What it does.** The loot pile's size reads the bonus through a cap of 4:

```
Sailing("MaxChests") = min(34, round(5 + GemItemsPurchased[129] + min(4, Sailing("ArtifactBonus", 19, 0)) + Tasks[2][4][2] + AchieveStatus(287) + AchieveStatus(290)))
```

The base form adds 2 and Ancient adds 4; Eldritch to Transcendent still add 4, not the 6 to 12 their text gives.

**The fix.** Raise or drop the `min(4, ...)` around `ArtifactBonus(19, 0)` in `MaxChests`, or word the forms to the cap.

## Pit O' Pages: "Works on all chars", read for the playing character only (1.23)

**What the game says.** Talent 237 reads `{x Spelunking Efficiency and +}% Spelunking Speed for finding Spelunky Pages! Works on all chars.`

**What it does.** Both bonuses are read with `GetTalentNumber`, which reads the playing character's own `SkillLevels`:

```
Spelunk("SpelunkingEfficiency"):... * max(1, GetTalentNumber(1, 237)) * ...
Spelunk("SpelunkingSpeed"): ... + GetTalentNumber(2, 237) ...
```

The talents beside it that do work on all characters, Spelunking Specialty (236) and Grand Vein (238), are read with `getbonus2(1, 236, -1)`, which takes the highest level across every character on the account. Only a character with Pit O' Pages gets it.

**The fix.** Read 237 with `getbonus2(1, 237, -1)` and `getbonus2(2, 237, -1)`, as 236 and 238 are.

## Nobisect: the blessing's 50 a level is scaled by the character's efficiency (1.23)

**What the game says.** The blessing reads `+{ All Skill Efficiency`, and `GodsInfo[2][14]` holds 50 a level.

**What it does.** `Divinity("BlesssBonus", 2)` alone multiplies it by a factor from the character's own efficiency:

```
B = max(1, SkillStats("AllEfficiencies") + ((MinEff + ChopEff) / 100)^2 + ((STR + AGI + WIS) / 3)^0.5 / 7)
blessing = Divinity[30] * 50 * min(1.8, max(0.1, 4 * (0.01 * (B + 10000) / max(10 * B + 10, 1))^2))
```

The factor is 1.8 at the start, 1 at B of about 19, and 0.1 from B of about 63: a grown character gets 5 a level, a tenth of what the table says. Read by `AllBaseSkillEff`.

**The fix.** If the scaling is meant, say it in the text; if not, drop the factor from god 2's branch.

## Killroy: reconfirmed (1.23)

Only the Masterclass drops (offer 16) and World 7 skill EXP (offer 17) upgrades are reduced (`1 + v/100` on a value shown as `{x`; 100 purchases show 1.44x and apply ×1.0143). Every other upgrade the shop shows applies as shown, except "Permanently boosts something..." (offer 19), whose bonus (`KillroyBonuses` 7) no code reads.
