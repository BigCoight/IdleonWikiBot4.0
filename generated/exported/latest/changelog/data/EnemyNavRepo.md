# Enemy Nav — Enemies

1.25 → 1.26. *23 added, 29 removed.*

| | What | Was | Is now |
| --- | --- | --- | --- |
| **new** | **Poisonic Frog  (frogP)** | | |
| | Next | -- | frogD |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Globohopper  (frogD)** | | |
| | Prev | -- | frogP |
| | Next | -- | frogY |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **King Frog  (frogY)** | | |
| | Prev | -- | frogD |
| | Next | -- | frogR |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Lava Slimer  (frogR)** | | |
| | Prev | -- | frogY |
| | Next | -- | frogW |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Chromatium Frog  (frogW)** | | |
| | Prev | -- | frogR |
| | Next | -- | frogGG |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Eldritch Croaker  (frogGG)** | | |
| | Prev | -- | frogW |
| | Next | -- | frogGR |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Grandfrogger  (frogGR)** | | |
| | Prev | -- | frogGG |
| | Next | -- | frogGR2 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Rotting Grandfrogger  (frogGR2)** | | |
| | Prev | -- | frogGR |
| | Next | -- | frogGR3 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Forlorn Grandfrogger  (frogGR3)** | | |
| | Prev | -- | frogGR2 |
| | Next | -- | frogGR4 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Vengeful Grandfrogger  (frogGR4)** | | |
| | Prev | -- | frogGR3 |
| | Next | -- | target |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Target  (target)** | | |
| | Prev | -- | frogGR4 |
| | Next | -- | rocky |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Grumblo  (rocky)** | | |
| | Prev | -- | target |
| | Next | -- | steakR |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Beefie  (steakR)** | | |
| | Prev | -- | rocky |
| | Next | -- | totem |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Lazlo  (totem)** | | |
| | Prev | -- | steakR |
| | Next | -- | cactus |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Cactopunk  (cactus)** | | |
| | Prev | -- | totem |
| | Next | -- | potatoB |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Crescent Spud  (potatoB)** | | |
| | Prev | -- | cactus |
| | Next | -- | snakeZ |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Snakenhotep  (snakeZ)** | | |
| | Prev | -- | potatoB |
| | Next | -- | snakeZ2 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Enraged Snakenhotep  (snakeZ2)** | | |
| | Prev | -- | snakeZ |
| | Next | -- | snakeZ3 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Inevitable Snakenhotep  (snakeZ3)** | | |
| | Prev | -- | snakeZ2 |
| | Next | -- | iceknight |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Ice Guard  (iceknight)** | | |
| | Prev | -- | snakeZ3 |
| | Next | -- | iceBossZ |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Glaciaxus  (iceBossZ)** | | |
| | Prev | -- | iceknight |
| | Next | -- | iceBossZ2 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Golden Glaciaxus  (iceBossZ2)** | | |
| | Prev | -- | iceBossZ |
| | Next | -- | iceBossZ3 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **new** | **Caustic Glaciaxus  (iceBossZ3)** | | |
| | Prev | -- | iceBossZ2 |
| | Has crystal | -- | True |
| | Has card | -- | True |
| | *1 more, not shown* | | |
| **gone** | **Glunko The Massive  (slimeB)** | | |
| | Next | babayaga | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Baba Yaga  (babayaga)** | | |
| | Prev | slimeB | -- |
| | Next | poopBig | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Dr Defecaus  (poopBig)** | | |
| | Prev | babayaga | -- |
| | Next | poopD | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Boop  (poopD)** | | |
| | Prev | poopBig | -- |
| | Next | wolfA | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Amarok  (wolfA)** | | |
| | Prev | poopD | -- |
| | Next | wolfB | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chaotic Amarok  (wolfB)** | | |
| | Prev | wolfA | -- |
| | Next | wolfC | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Radiant Amarok  (wolfC)** | | |
| | Prev | wolfB | -- |
| | Next | babaHour | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Biggie Hours  (babaHour)** | | |
| | Prev | wolfC | -- |
| | Next | babaMummy | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **King Doot  (babaMummy)** | | |
| | Prev | babaHour | -- |
| | Next | Boss2A | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Efaunt  (Boss2A)** | | |
| | Prev | babaMummy | -- |
| | Next | Boss2B | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chaotic Efaunt  (Boss2B)** | | |
| | Prev | Boss2A | -- |
| | Next | Boss2C | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Gilded Efaunt  (Boss2C)** | | |
| | Prev | Boss2B | -- |
| | Next | mini3a | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Dilapidated Slush  (mini3a)** | | |
| | Prev | Boss2C | -- |
| | Next | Boss3A | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chizoar  (Boss3A)** | | |
| | Prev | mini3a | -- |
| | Next | Boss3B | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chaotic Chizoar  (Boss3B)** | | |
| | Prev | Boss3A | -- |
| | Next | Boss3C | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Blighted Chizoar  (Boss3C)** | | |
| | Prev | Boss3B | -- |
| | Next | mini4a | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Mutated Mush  (mini4a)** | | |
| | Prev | Boss3C | -- |
| | Next | Boss4A | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Massive Troll  (Boss4A)** | | |
| | Prev | mini4a | -- |
| | Next | Boss4B | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chaotic Troll  (Boss4B)** | | |
| | Prev | Boss4A | -- |
| | Next | Boss4C | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Blitzkrieg Troll  (Boss4C)** | | |
| | Prev | Boss4B | -- |
| | Next | mini5a | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Domeo Magmus  (mini5a)** | | |
| | Prev | Boss4C | -- |
| | Next | Boss5A | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Kattlekruk  (Boss5A)** | | |
| | Prev | mini5a | -- |
| | Next | Boss5B | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chaotic Kattlekruk  (Boss5B)** | | |
| | Prev | Boss5A | -- |
| | Next | Boss5C | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Sacrilegious Kattlekruk  (Boss5C)** | | |
| | Prev | Boss5B | -- |
| | Next | mini6a | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Demented Spiritlord  (mini6a)** | | |
| | Prev | Boss5C | -- |
| | Next | Boss6A | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Emperor  (Boss6A)** | | |
| | Prev | mini6a | -- |
| | Next | Boss6B | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Chaotic Emperor  (Boss6B)** | | |
| | Prev | Boss6A | -- |
| | Next | Boss6C | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Sovereign Emperor  (Boss6C)** | | |
| | Prev | Boss6B | -- |
| | Next | fm_rat | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
| **gone** | **Verminous  (fm_rat)** | | |
| | Prev | Boss6C | -- |
| | Has crystal | True | -- |
| | Has card | True | -- |
| | *1 more, not shown* | | |
