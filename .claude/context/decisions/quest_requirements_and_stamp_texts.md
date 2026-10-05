# Quest requirements and stamp texts

Decided by the maintainer on 2026-10-05, from the survey of 1.22 (bundle
`49a106e5ea60`).

## Quest conditions

**Measured.** All 302 `CustomArray` conditions in `DialogueDefinitions` carry
`GreaterEqual`. N.js checks a condition in two places (offsets 13497217 and
13506675): `GreaterEqual` is `QuestStatus[i] >= target`, `LesserEqual` is
`<=`, and any other word fails the check. Live `Module:Quest/data.json` (1.22)
wrote all 302 with `>`, across 217 of 347 quests.

1. **The sign is the literal character**: `≥` for `GreaterEqual`, `≤` for
   `LesserEqual` (`Kill Pots: ≥ 99999`). Chosen over `&ge;`, which puts markup in
   the data and the Cargo rows, and over the words "at least".
2. **A word the game does not check is reported and written as it stands**
   (`Kills: Greater 5`, plus a `version.problem`), so a new kind shows on the
   page instead of a guessed sign. Chosen over failing the build.

## Stamp calculator text

**Measured.** Each stamp has two game texts. `CustomLists.StampDescriptions`
(the item's `bonus`, Cargo `StampData.EffectText`) is the stamp window's main
line (N.js 3893915) and the infobox's Bonus. Column 11 of the stamp's
`desc_line1` (`upgradeText`, Cargo `UpgradeText`) is drawn once, on the window's
over-level line at the over-level value (3902567); the calculator showed it.

Of 128 stamps, after dropping `+` and the `{`/`{}` mark: 45 the same, 77 wording
only (Multikill's `Overkill` among them: the key `Overkill` is read by
`MultiKill_base`, 7721400), 4 drop the `%` the effect is (Feather 4103787,
Lil' Mining Baggy 4097785, Choppin' Bag 4099252, Matty Bag 4101126, each a
percent), and 2 name a different stat:

| Stamp | Main line | `upgradeText` | Effect key read at |
| --- | --- | --- | --- |
| Hermes Stamp | `+{ AGI` | `{} STR` | `BaseAGI` in the `"AGI"==e` total, 4140463 |
| Gold Ball Stamp | `+{% reduced golden ball cost for upgrades` | `{}% HP Food Effect` | `GoldBallz` in `ArcadeCost`, 7755366 |

3. **The calculator shows the main line for all 128.** `Module:ItemSections`
   fills `text` from `EffectText`, its `+{` written as `{}`. It is the line the
   game leads with, the infobox already shows it, and it names the stat the
   effect key feeds on both different-stat stamps. Chosen over an override for
   two stamps (which leaves the four missing a `%`) and over printing both lines
   (which keeps `HP Food Effect` on Gold Ball).

The stat mapping from `StatBonusRepo` is evidence only here: the rebuilt
repository maps `BaseAGI` to AGI and leaves `GoldBallz` unmapped, since no
stored stat formula reads it; the fix does not depend on it.
