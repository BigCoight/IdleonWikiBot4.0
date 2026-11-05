# Worlds stations without a wiki name: what the game says (1.25)

Read from the 1.25 bundle: each station's click, the menu it opens (`MenuType2`) and the text and pictures that menu's code draws. Proposed names go to `Module:Worlds/names.json` (the wiki's page); uploads take the same name.

| Area | Sprite | Click / menu | What the menu's code draws | Proposed name |
| --- | --- | --- | --- | --- |
| Encroaching Forest Villas | BossDoor | `_event_Door`, 16 | BossInfo; the world's boss fight is Amarok's (map 29) | Door to Amarok |
| Djonnuttown | BossDoor2 | `_event_Door`, 16 | Efaunt's fight (map 66) | Door to Efaunt |
| Crystal Basecamp | BossDoor3 | `_event_BossDoor`, 16 | Chizoar's fight (map 114) | Door to Chizoar |
| Enclave of Eyes | BossDoor2 | 16 | Massive Troll's fight (map 165) | Door to Massive Troll |
| Miner Mole Outskirts | BossDoor2 | 16 | Kattlekruk's fight (map 214) | Door to Kattlekruk |
| Valley Of The Beans | Ballio | `_event_HoopsShop`, 84 | HoopShop pictures, HoopsUpgCost | Hoops Shop |
| Valley Of The Beans | AhoopsBlob | actor click, no menu | "You have to wait another…" (the minigame's cooldown) | Hoops (minigame) |
| Winding Willows | Dartio | `_event_darts`, 87 | DartShop pictures | Darts Shop |
| The Royal Castle | RGstat, RGstatC | actor click, 105 | RoyalG, ArmoryUpg, "Royal Statue" | Royal Statues / Royal Armory |
| Frostbite Towndra | LilC | actor click, 79 | Compass pictures and upgrades | Compass |
| 7 World 6 areas | Summz | actor click, 59 | Summon, SumUpg | Summoning |
| Magma Rivertown | BlobG | `_event_BlobGConvertT`, 48 | Divinity, Sailing, CAPTAIN_RECRUITMENT (shared code) | unclear |
| Spirit Village | BN | `_event_BlobGConvertT`, 58 | Summoning stones (SummRock, SumStand) | unclear |
| Spirit Village | Stall | `_event_GardenMarket`, 55 | Exotic purchases (farming) | Exotic Market |
| Spirit Village | Compost | `_event_GardenTrowel`, 54 | "Plant seeds by clicking empty land" | Farming |
| Spirit Village | Toucan3 | actor click, no menu | beside Portale Peacock's code | a third portal bird (unclear) |
| Emperor's Castle Doorstep | poster | `_event_OnRegion`, 78 | EmperorBon, Empz | Emperor Showdown |
| Shimmerfin Grove | LilMena | `_event_LilMenagerie`, 109 | Menagerie | Menagerie |
| Pirate Upper Deck | PirateShop | `_event_clicknotice2Copy`, 99 | Glimbo pictures and trades | Glimbo |
| Deepwater Docks | Bottle | mouse-bounds click, no menu | Clam Pearl text nearby | unclear |
| Enclave of Eyes | Deadeyz | actor click, no menu | beside Producer Pelican's code | unclear |
| The Rift | RiftBonus | actor click, no menu | "RIFT_" text | Rift Bonus |
| Middle of Nowhere | Construb | actor click, no menu | nothing readable | unclear |
| Molten Edge | Jelliefish | actor click, no menu | nothing readable | unclear |

**The Royal Castle** (map 43, `GrasslandsH`) is entered from Freefall Caverns. The game places its statues by code (the scene makes RGstat and RGstatC), and the bot reads them, but the Worlds article has no section for The Royal Castle, so they show nowhere.
