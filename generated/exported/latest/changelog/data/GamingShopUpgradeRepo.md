# Gaming Shop Upgrade — Worlds/5

1.22 → 1.23. *added whole, 21 rows.*

| | What | Was | Is now |
| --- | --- | --- | --- |
| **new** | **Little Sprinkler** | | |
| | Bonus curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Text | -- | Recharges +{% faster |
| | Bonus formula | -- | jsround(L) |
| | Cost formula | -- | 2 * pow(10, 5) / 4 * pow(1.4, L) |
| **new** | **Dirty Shovel** | | |
| | Shop | -- | import |
| | Index | -- | 1 |
| | Text | -- | +{% big nugget luck |
| | Bonus formula | -- | floor(10 * (1 + pow(60 * L / (250 + L), 1.7))) / 10 |
| | Cost formula | -- | 3 * pow(10, 6) / 4 * pow(1.4, L) |
| **new** | **Autumn Squirrel** | | |
| | Bonus curve | -- | {"kind": "add", "per": 5, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Index | -- | 2 |
| | Text | -- | +{% acorns found |
| | Bonus formula | -- | jsround(5 * L) |
| | Cost formula | -- | 5 * pow(10, 8) / 4 * pow(1.4, L) |
| **new** | **Elegant Seashell** | | |
| | Bonus curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Index | -- | 3 |
| | Text | -- | +{% ₣ per Rank |
| | Bonus formula | -- | jsround(L) |
| | Cost formula | -- | 1 * pow(10, 12) / 4 * pow(1.4, L) |
| **new** | **Kitsune Roxie** | | |
| | Bonus curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Index | -- | 4 |
| | Text | -- | +{% faster active bonus |
| | Bonus formula | -- | jsround(L) |
| | Cost formula | -- | 15 * pow(10, 14) / 4 * pow(1.4, L) |
| **new** | **Bog Log** | | |
| | Shop | -- | import |
| | Index | -- | 5 |
| | Text | -- | {% chance for free game |
| | Bonus formula | -- | floor(60 * L / (100 + L) * 10) / 10 |
| | Cost formula | -- | 80 * pow(10, 17) / 4 * pow(1.4, L) |
| **new** | **POiNG Controller** | | |
| | Bonus curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Index | -- | 6 |
| | Text | -- | No bonus. It's all skill. |
| | Bonus formula | -- | jsround(L) |
| | Cost formula | -- | 375 * pow(10, 21) / 4 * pow(1.4, L) |
| **new** | **Immortal Snail** | | |
| | Bonus curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Index | -- | 7 |
| | Text | -- | +{% chance for 2x daily mail |
| | Bonus formula | -- | jsround(L) |
| | Cost formula | -- | 611 * pow(10, 27) / 4 * pow(1.4, L) |
| **new** | **King Rat of Olde** | | |
| | Bonus curve | -- | {"kind": "add", "per": 1, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | import |
| | Index | -- | 8 |
| | Text | -- | +{% chance to find Crowns |
| | Bonus formula | -- | jsround(L) |
| | Cost formula | -- | 1 * pow(10, 50) / 4 * pow(1.4, L) |
| **new** | **Autumn Squirrel (Upgrade 1)** | | |
| | Bonus curve | -- | {"kind": "decay", "per": 0, "base": 1, "every": 0, "x1": 8, "x2": 250… |
| | Shop | -- | acorn |
| | Text | -- | x{₣ |
| | Bonus formula | -- | 1 + 8 * L / (250 + L) |
| | Cost formula | -- | 1 + L + 2 * max(0, L - 5) |
| **new** | **King Rat of Olde (Upgrade 1)** | | |
| | Bonus curve | -- | {"kind": "add", "per": 5, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | rat |
| | Text | -- | +{% extra King Tokens/hr |
| | Bonus formula | -- | 5 * L |
| | Cost formula | -- | 2 * (pow(1.15, L) + L) |
| **new** | **Autumn Squirrel (Upgrade 2)** | | |
| | Shop | -- | acorn |
| | Index | -- | 1 |
| | Text | -- | +{% faster |
| | Bonus formula | -- | pow(3 * L, 0.8) |
| | Cost formula | -- | 1 + L + 2 * max(0, L - 5) |
| **new** | **King Rat of Olde (Upgrade 2)** | | |
| | Bonus curve | -- | {"kind": "add", "per": 3, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | rat |
| | Index | -- | 1 |
| | Text | -- | }x Palette Luck Multi |
| | Bonus formula | -- | 3 * L |
| | Cost formula | -- | 2 * (pow(1.15, L) + L) |
| **new** | **Autumn Squirrel (Upgrade 3)** | | |
| | Shop | -- | acorn |
| | Index | -- | 2 |
| | Text | -- | Luck by +{% |
| | Bonus formula | -- | pow(L, 0.8) |
| | Cost formula | -- | 4 + L + 3 * max(0, L - 5) |
| **new** | **King Rat of Olde (Upgrade 3)** | | |
| | Bonus curve | -- | {"kind": "add", "per": 2, "base": 0, "every": 0, "x1": 0, "x2": 0, "r… |
| | Shop | -- | rat |
| | Index | -- | 2 |
| | Text | -- | }x chance to find Crowns |
| | Bonus formula | -- | 2 * L |
| | Cost formula | -- | 2 * (pow(1.15, L) + L) |
| **new** | **Mutation (Upgrade)** | | |
| | Shop | -- | mutate |
| | Bonus formula | -- | 0.13 + 0.11 * L / (150 + L) |
| | Cost formula | -- | (25 + (10 * (L + 1) + pow(L + 1, 2))) * pow(1.3, L) |
| **new** | **Bog Log (Highest Round)** | | |
| | Shop | -- | log |
| | Bonus formula | -- | max(1, pow(1.2, L - 1)) |
| **new** | **Immortal Snail (Success Chance)** | | |
| | Shop | -- | snail |
| | Bonus formula | -- | ifless(24, L, min(1, (1 - 0.6 * pow(L - 24, 0.16)) * (1 + 0 / 100) * … |
| **new** | **Immortal Snail (Reset Chance If It Fails)** | | |
| | Shop | -- | snail |
| | Index | -- | 1 |
| | Bonus formula | -- | ifless(24, L, max(0, (pow(L + (0 - 24), 0.19) - 0.9) / (1 + 60 * 0 / … |
| **new** | **Immortal Snail (Bits Multiplier)** | | |
| | Shop | -- | snail |
| | Index | -- | 2 |
| | Bonus formula | -- | pow(2, max(0, min(25, L))) * pow(1.5, max(0, min(25, L - 25))) |
| **new** | **King Rat of Olde (Crown Chance)** | | |
| | Shop | -- | crown |
| | Bonus formula | -- | min(1, 0.05 * (1 + 0.5 * 0) * (1 + 0 / 100) * (1 + 0 / 100) * (1 + (0… |
