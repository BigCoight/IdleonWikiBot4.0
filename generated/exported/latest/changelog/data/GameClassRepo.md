# Game Class — Misc

1.22 → 1.23. *1 removed, 28 changed.*

| | What | Was | Is now |
| --- | --- | --- | --- |
|  | **BEGINNER** | | |
| | Bonus curve | (no such field) | -- |
| | Index | 0 | 1 |
| | Family scaling | -- | 0 per level (add) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | Z | Base Damage |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | -- |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **JOURNEYMAN** | | |
| | Bonus curve | (no such field) | {"kind": "intervalAdd", "per": 0, "base": 0, "every": 0, "x1": 1, "x2… |
| | Index | 1 | 2 |
| | Family bonus | NO FAMILY BONUS | +{ TOTAL LUK |
| | Family scaling | -- | 1, plus 1 every 5 levels (intervalAdd) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | Base Damage | % Rare Drop Chance |
| | Account bonus level | 0 | 9 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 3 |
| | Second curve | (no such field) | -- |
| | x1 | 0 | (no such field) |
| | x2 | 0 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **MAESTRO** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 6, "x2": 100… |
| | Index | 2 | 3 |
| | Family bonus | +{ TOTAL LUK | +{% PRINTER SAMPLE SIZE |
| | Family scaling | -- | approaches 6, half of it at level 100 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | % Rare Drop Chance | % Exp Gained Instantly After Leveling Up a skill |
| | Account bonus level | 9 | 29 |
| | Promotions 1 | 3 | 4 |
| | Family bonus order | (no such field) | 10 |
| | Second curve | (no such field) | -- |
| | x1 | 1 | (no such field) |
| | x2 | 5 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **VOIDWALKER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 5, "x2": 250… |
| | Index | 3 | 4 |
| | Family bonus | +{% PRINTER SAMPLE SIZE | +{% FIGHTING AFK GAINS |
| | Family scaling | -- | approaches 5, half of it at level 250 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | % Exp Gained Instantly After Leveling Up a skill | % bonus exp gain for all skills |
| | Account bonus level | 29 | 69 |
| | Promotions 1 | 4 | 5 |
| | Family bonus order | (no such field) | 17 |
| | Second curve | (no such field) | -- |
| | x1 | 6 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **INFINILYTE** | | |
| | Bonus curve | (no such field) | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Index | 4 | 5 |
| | Family bonus | +{% FIGHTING AFK GAINS | INFINILYTE |
| | Family scaling | -- | 1 per level (add) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | % bonus exp gain for all skills | % bonus exp gain for Class level |
| | Account bonus level | 69 | 129 |
| | Promotions 1 | 5 | -- |
| | Family bonus order | (no such field) | 24 |
| | Second curve | (no such field) | -- |
| | x1 | 5 | (no such field) |
| | x2 | 250 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **RAGE BASICS** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 5, "x2": 250… |
| | Index | 5 | 6 |
| | Family bonus | INFINILYTE | NO FAMILY BONUS |
| | Family scaling | -- | approaches 5, half of it at level 250 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | % bonus exp gain for Class level | RAGE BASICS |
| | Account bonus level | 129 | 0 |
| | Family bonus order | (no such field) | -- |
| | Second curve | (no such field) | -- |
| | x1 | 1 | (no such field) |
| | x2 | 0 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **WARRIOR** | | |
| | Bonus curve | (no such field) | {"kind": "intervalAdd", "per": 0, "base": 0, "every": 0, "x1": 1, "x2… |
| | Index | 6 | 7 |
| | Family bonus | NO FAMILY BONUS | +{ TOTAL STR |
| | Family scaling | -- | 1, plus 1 every 5 levels (intervalAdd) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | RAGE BASICS | WARRIOR |
| | Account bonus level | 0 | 9 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 0 |
| | Second curve | (no such field) | -- |
| | x1 | 5 | (no such field) |
| | x2 | 250 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **BARBARIAN** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 25, "x2": 10… |
| | Index | 7 | 8 |
| | Family bonus | +{ TOTAL STR | +{ WEAPON POWER |
| | Family scaling | -- | approaches 25, half of it at level 100 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | WARRIOR | BARBARIAN |
| | Account bonus level | 9 | 29 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 4 |
| | Second curve | (no such field) | -- |
| | x1 | 1 | (no such field) |
| | x2 | 5 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **SQUIRE** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 40, "x2": 10… |
| | Index | 8 | 9 |
| | Family bonus | +{ WEAPON POWER | +{% TOTAL HP |
| | Family scaling | -- | approaches 40, half of it at level 100 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | BARBARIAN | SQUIRE |
| | Promotions 1 | 10 | 12 |
| | Family bonus order | (no such field) | 5 |
| | Second curve | (no such field) | -- |
| | x1 | 25 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **BLOOD BERSERKER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 20, "x2": 18… |
| | Index | 9 | 10 |
| | Family bonus | +{% TOTAL HP | +{% TOTAL DAMAGE |
| | Family scaling | -- | approaches 20, half of it at level 180 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | SQUIRE | BLOOD BERSERKER |
| | Account bonus level | 29 | 69 |
| | Promotions 1 | 12 | 14 |
| | Family bonus order | (no such field) | 11 |
| | Second curve | (no such field) | -- |
| | x1 | 40 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **DIVINE KNIGHT** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 50, "x2": 15… |
| | Index | 11 | 12 |
| | Family bonus | NOPE | +{% Refinery Speed |
| | Family scaling | -- | approaches 50, half of it at level 150 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | DEATH BRINGER | DIVINE KNIGHT |
| | Promotions 1 | 13 | 16 |
| | Family bonus order | (no such field) | 12 |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **DEATH BRINGER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 60, "x2": 80… |
| | Index | 13 | 14 |
| | Family bonus | NOPE | +{% KILL PER KILL |
| | Family scaling | -- | approaches 60, half of it at level 800 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | ROYAL GUARDIAN | FILLER |
| | Account bonus level | 69 | 129 |
| | Promotions 1 | 17 | -- |
| | Family bonus order | (no such field) | 18 |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **ROYAL GUARDIAN** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 10, "x2": 80… |
| | Index | 15 | 16 |
| | Family bonus | FILLER | +{% DROP RATE MULTIPLIER |
| | Family scaling | -- | approaches 10, half of it at level 800 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Family bonus order | (no such field) | 19 |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **CALM BASICS** | | |
| | Bonus curve | (no such field) | -- |
| | Index | 17 | 18 |
| | Family bonus | FILLER | NO FAMILY BONUS |
| | Family scaling | -- | 0 per level (add) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | FILLER | CALM BASICS |
| | Account bonus level | 129 | 0 |
| | Family bonus order | (no such field) | -- |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **ARCHER** | | |
| | Bonus curve | (no such field) | {"kind": "intervalAdd", "per": 0, "base": 0, "every": 0, "x1": 1, "x2… |
| | Index | 18 | 19 |
| | Family bonus | NO FAMILY BONUS | +{ TOTAL AGI |
| | Family scaling | -- | 1, plus 1 every 5 levels (intervalAdd) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | CALM BASICS | ARCHER |
| | Account bonus level | 0 | 9 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 1 |
| | Second curve | (no such field) | -- |
| | x1 | 0 | (no such field) |
| | x2 | 0 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **BOWMAN** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 38, "x2": 10… |
| | Index | 19 | 20 |
| | Family bonus | +{ TOTAL AGI | +{% EXP WHEN FIGHT MONSTERS ACTIVELY |
| | Family scaling | -- | approaches 38, half of it at level 100 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | ARCHER | BOWMAN |
| | Account bonus level | 9 | 29 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 6 |
| | Second curve | (no such field) | -- |
| | x1 | 1 | (no such field) |
| | x2 | 5 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **HUNTER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 30, "x2": 10… |
| | Index | 20 | 21 |
| | Family bonus | +{% EXP WHEN FIGHT MONSTERS ACTIVELY | +{% EFFICIENCY FOR ALL SKILLS |
| | Family scaling | -- | approaches 30, half of it at level 100 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | BOWMAN | HUNTER |
| | Promotions 1 | 22 | 25 |
| | Family bonus order | (no such field) | 7 |
| | Second curve | (no such field) | -- |
| | x1 | 38 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **SIEGE BREAKER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 20, "x2": 17… |
| | Index | 21 | 22 |
| | Family bonus | +{% EFFICIENCY FOR ALL SKILLS | +{% FASTER MINIMUM BOAT TRAVEL TIME |
| | Family scaling | -- | approaches 20, half of it at level 170 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | HUNTER | SIEGE BREAKER |
| | Account bonus level | 29 | 69 |
| | Promotions 1 | 25 | 23 |
| | Family bonus order | (no such field) | 13 |
| | Second curve | (no such field) | -- |
| | x1 | 30 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **BEAST MASTER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 5, "x2": 180… |
| | Index | 24 | 25 |
| | Family bonus | WIND WALKER | +{% ALL SKILL AFK GAINS |
| | Family scaling | -- | approaches 5, half of it at level 180 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | WIND WALKER | BEAST MASTER |
| | Promotions 1 | 28 | 29 |
| | Family bonus order | (no such field) | 14 |
| | Second curve | (no such field) | -- |
| | x1 | 25 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **WIND WALKER** | | |
| | Bonus curve | (no such field) | {"kind": "decayMulti", "per": 0, "base": 0, "every": 0, "x1": 1.4, "x… |
| | Index | 28 | 29 |
| | Family bonus | FILLER | {千 COINS FROM MOBS |
| | Family scaling | -- | multiplier approaching 2.4x, half of it at level 800 (decayMulti) |
| | Second family scaling | -- | txt(0, 0) |
| | Family bonus order | (no such field) | 21 |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **SAVVY BASICS** | | |
| | Bonus curve | (no such field) | -- |
| | Index | 29 | 30 |
| | Family bonus | {千 COINS FROM MOBS | NO FAMILY BONUS |
| | Family scaling | -- | 0 per level (add) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | FILLER | SAVVY BASICS |
| | Account bonus level | 129 | 0 |
| | Family bonus order | (no such field) | -- |
| | Second curve | (no such field) | -- |
| | x1 | 1.4 | (no such field) |
| | x2 | 800 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **MAGE** | | |
| | Bonus curve | (no such field) | {"kind": "intervalAdd", "per": 0, "base": 0, "every": 0, "x1": 1, "x2… |
| | Index | 30 | 31 |
| | Family bonus | NO FAMILY BONUS | +{ TOTAL WIS |
| | Family scaling | -- | 1, plus 1 every 5 levels (intervalAdd) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | SAVVY BASICS | WIZARD |
| | Account bonus level | 0 | 9 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 2 |
| | Second curve | (no such field) | -- |
| | x1 | 0 | (no such field) |
| | x2 | 0 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **WIZARD** | | |
| | Bonus curve | (no such field) | {"kind": "intervalAdd", "per": 0, "base": 0, "every": 0, "x1": 1, "x2… |
| | Index | 31 | 32 |
| | Family bonus | +{ TOTAL WIS | +{ STAR TAB TALENT POINTS |
| | Family scaling | -- | 1, plus 1 every 6 levels (intervalAdd) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus | WIZARD | FILLER |
| | Account bonus level | 9 | 29 |
| | Promotions | -- | -- |
| | Family bonus order | (no such field) | 8 |
| | Second curve | (no such field) | -- |
| | x1 | 1 | (no such field) |
| | x2 | 5 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **SHAMAN** | | |
| | Bonus curve | (no such field) | {"kind": "decayMulti", "per": 0, "base": 0, "every": 0, "x1": 0.4, "x… |
| | Index | 32 | 33 |
| | Family bonus | +{ STAR TAB TALENT POINTS | {千@HIGHER BONUSES FROM GOLDEN FOODS |
| | Family scaling | -- | multiplier approaching 1.4x, half of it at level 100 (decayMulti) |
| | Second family scaling | -- | txt(0, 0) |
| | Promotions 1 | 34 | 36 |
| | Family bonus order | (no such field) | 9 |
| | Second curve | (no such field) | -- |
| | x1 | 1 | (no such field) |
| | x2 | 6 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **ELEMENTAL SORCERER** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 20, "x2": 35… |
| | Index | 33 | 34 |
| | Family bonus | {千@HIGHER BONUSES FROM GOLDEN FOODS | +{ LV FOR ALL TALENTS ABOVE LV 1 |
| | Family scaling | -- | approaches 20, half of it at level 350 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Account bonus level | 29 | 69 |
| | Promotions 1 | 36 | 35 |
| | Family bonus order | (no such field) | 15 |
| | Second curve | (no such field) | -- |
| | x1 | 0.4 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **SPIRITUAL MONK** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 25, "x2": 10… |
| | Index | 34 | 35 |
| | Family bonus | +{ LV FOR ALL TALENTS ABOVE LV 1 | SPIRITUAL MONK |
| | Family scaling | -- | approaches 25, half of it at level 100 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Promotions 1 | 35 | 37 |
| | Family bonus order | (no such field) | -- |
| | Second curve | (no such field) | -- |
| | x1 | 20 | (no such field) |
| | x2 | 350 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **BUBONIC CONJUROR** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 5, "x2": 180… |
| | Index | 35 | 36 |
| | Family bonus | SPIRITUAL MONK | +{% ALL STAT. STR, AGI, WIS, LUK. |
| | Family scaling | -- | approaches 5, half of it at level 180 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Promotions 1 | 37 | 40 |
| | Family bonus order | (no such field) | 16 |
| | Second curve | (no such field) | -- |
| | x1 | 25 | (no such field) |
| | x2 | 100 | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
|  | **ARCANE CULTIST** | | |
| | Bonus curve | (no such field) | {"kind": "decay", "per": 0, "base": 0, "every": 0, "x1": 12, "x2": 80… |
| | Index | 39 | 40 |
| | Family bonus | FILLER | +{% TOTAL DMG MULTIPLIER |
| | Family scaling | -- | approaches 12, half of it at level 800 (decay) |
| | Second family scaling | -- | txt(0, 0) |
| | Family bonus order | (no such field) | 23 |
| | Second curve | (no such field) | -- |
| | x1 | -- | (no such field) |
| | x2 | -- | (no such field) |
| | x3 |  | (no such field) |
| | x4 |  | (no such field) |
| | x5 | txt | (no such field) |
| **gone** | **MINING** | | |
| | Index | 41 | -- |
| | Family bonus | FILLER | -- |
| | Family scaling | txt | -- |
| | Account bonus | FILLER | -- |
| | Account bonus level | 129 | -- |
| | x5 | txt | -- |
