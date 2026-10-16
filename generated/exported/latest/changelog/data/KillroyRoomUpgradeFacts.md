# Killroy Room Upgrade Facts — Misc

1.22 → 1.23. *added whole, 6 rows.*

| | What | Was | Is now |
| --- | --- | --- | --- |
| **new** | **106** | | |
| | Name | -- | Run time |
| | Picture | -- | Killroy Upgrade 1.png |
| | Kind | -- | value |
| | Formula | -- | 100 + L |
| | Terms 1 | -- | {"symbol": "S", "means": "the level of the Equinox upgrade Shades of … |
| | At level one | -- | 101 |
| | Per level | -- | 1 |
| | Offered | -- | round(3 + S) |
| **new** | **107** | | |
| | Position | -- | 1 |
| | Name | -- | Talent Point drops |
| | Picture | -- | Killroy Upgrade 2.png |
| | Runs to unlock | -- | 2 |
| | Kind | -- | chance |
| | Formula | -- | (1 + 0.05 · L) / max(10, T^2 + 10 · (T + 1)) |
| | Terms | -- | [{"symbol": "T", "means": "Talent Points this account has had from Ki… |
| | Needs level | -- | True |
| | At level one | -- | 0.105 |
| | Per level | -- | 0.005 |
| | Item cycle | -- | 1) TalentPoint1 · 2) TalentPoint2 · 3) TalentPoint3 · 4) TalentPoint4… |
| | Offered | -- | round(3 + S) |
| **new** | **108** | | |
| | Position | -- | 2 |
| | Name | -- | Skull drops |
| | Picture | -- | Killroy Upgrade 3.png |
| | Runs to unlock | -- | 16 |
| | Kind | -- | chance |
| | Formula | -- | (1 + M / 100) · min(0.25, 0.25 · (1 + L / 100) · max(0.1, 1 − 0.995 ·… |
| | Terms | -- | [{"symbol": "K", "means": "kills so far in the run", "runAt": 1000000… |
| | At level one | -- | 0.02525 |
| | Cap level | -- | 900 |
| | Drops 1 | -- | {"item": "Quest69", "share": 1} |
| | Offered | -- | round(3 + S) |
| **new** | **109** | | |
| | Position | -- | 3 |
| | Name | -- | Extra spawns |
| | Picture | -- | Killroy Upgrade 4.png |
| | Runs to unlock | -- | 36 |
| | Kind | -- | count |
| | Formula | -- | L / 100 |
| | Terms 1 | -- | {"symbol": "S", "means": "the level of the Equinox upgrade Shades of … |
| | At level one | -- | 0.01 |
| | Per level | -- | 0.01 |
| | Offered | -- | round(3 + S) |
| **new** | **110** | | |
| | Position | -- | 4 |
| | Name | -- | Dungeon Credit drops |
| | Picture | -- | Killroy Upgrade 5.png |
| | Runs to unlock | -- | 64 |
| | Kind | -- | chance |
| | Formula | -- | 0.01 · (1 + L / 100) |
| | Terms 1 | -- | {"symbol": "S", "means": "the level of the Equinox upgrade Shades of … |
| | Needs level | -- | True |
| | At level one | -- | 0.0101 |
| | Per level | -- | 0.0001 |
| | Drops | -- | [{"item": "DungCredits1", "share": 0.5}, {"item": "DungCredits2", "sh… |
| | Offered | -- | round(3 + S) |
| **new** | **111** | | |
| | Position | -- | 5 |
| | Name | -- | Pearl drops |
| | Picture | -- | Killroy Upgrade 6.png |
| | Runs to unlock | -- | 100 |
| | Kind | -- | chance |
| | Formula | -- | 0.002 · (1 + L / 100) |
| | Terms 1 | -- | {"symbol": "S", "means": "the level of the Equinox upgrade Shades of … |
| | Needs level | -- | True |
| | At level one | -- | 0.00202 |
| | Per level | -- | 0.00002 |
| | Drops | -- | [{"item": "Pearl4", "share": 0.5}, {"item": "Pearl5", "share": 0.45},… |
| | Offered | -- | round(3 + S) |
