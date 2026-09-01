# Where every NPC stands

**1.20d**, written by `core.tools.reports.npc_places`; do not hand-edit.

Two of the game's own sources place an NPC and a third, the wiki, declares where it is. This page puts them side by side and settles nothing: a declared location that disagrees with the map the NPC stands in is the developer's own inconsistency, and nothing in the data says which spelling was meant.

| | |
| --- | ---: |
| NPCs | 121 |
| placed in at least one map | 112 |
| placed in more than one | 9 |
| placed nowhere | 9 |
| declaring a location | 91 |
| placed **and** declaring one | 85 |
| of those, agreeing with a map it stands in | 80 |
| disagreeing | 5 |

Every placement says which source vouches for it. An actor is a figure standing on the map; the main-NPC table names a map's headline NPC and places nothing.

| Vouched for by | Placements |
| --- | ---: |
| both | 64 |
| an actor on the map only | 40 |
| the main-NPC table only | 19 |

## The 5 disagreements

Both sides are printed and neither is corrected. Two are the developer's own spelling and case, one names a place loosely, one records a kind of place rather than a place, and one is the declared field failing: it cannot hold two locations, so two were comma-joined into a single string.

| NPC | Declared | Shown as | The map itself |
| --- | --- | --- | --- |
| Secretkeeper | `Tutorial` | `TutorialA` | `TutorialA` |
| Obol Altar | `Encroaching Forest Villas, YumYum Grotto` | `YumYum Grotto` | `zDesertaTown` |
| Meel | `Secret` | `Meel's Crypt` | `SewerD` |
| Telescope | `Where The Branches End` | `Where the Branches End` | `TreeInteriorC` |
| Lord of the Hunt | `Trappers Folly` | `Trappers Folley` | `ySnowZ1` |

## The 9 placed nowhere

An empty list, never a nearest guess. Each one carries what is known about it instead.

| NPC | Kind | Declared location |
| --- | --- | --- |
| Bubbulyte | Event | Blunder Hills |
| Coastiolyte | Event | Blunder Hills |
| Egggulyte | Event | Blunder Hills |
| Falloween Pumpkin | Event | Blunder Hills |
| Game Message | -- | -- |
| Giftmas Blobulyte | Event | Blunder Hills |
| Loveulyte | Event | Blunder Hills |
| Luckulyte | -- | -- |
| Unmade Character | -- | -- |

The ones typed `Event` are seasonal and stand in no map the game ships all year. The rest declare nothing either, and an NPC that neither source places and the wiki does not describe is one this project has nothing to say about.

## The 9 in more than one map

Every map is listed. This is why the derived field is a list: one field cannot hold three maps, and a field that silently picks one is worse than one that admits all three.

| NPC | Maps |
| --- | --- |
| Bloo Radley | `uAquaA8` (Puffpuff Overpass) -- actor, `uAquaA9` (Pinpoint Summit) -- actor |
| Capital P | `xSpaceB3` (Jelly Cube Bridge) -- both, `xSpaceE1` (the name table does not name it) -- actor |
| Clown | `GrasslandaTown` (Blunder Hills) -- actor, `zDesertaTown` (YumYum Grotto) -- actor, `zFishingD` (YumYum Islands) -- actor |
| Gangster Gus | `zDesertCavernB` (Heaty Hole) -- both, `Dungeon2` (Gravel Tomb) -- actor |
| Sprout | `TreeInteriorA` (The Base Of The Bark) -- both, `TreeInteriorB` (Hollowed Trunk) -- actor |
| Tiki Chief | `ForestB` (Encroaching Forest Villas) -- both, `ForestBOSS` (End Of The Road) -- main |
| Tired Mole | `wLavaB6` (Miner Mole Outskirts) -- both, `zFishingD` (YumYum Islands) -- actor |
| Toadstall | `GrasslandsE` (Grandfrog's Backyard) -- both, `Dungeon1` (Grandfrog's Gazebo) -- both, `ColosseumA` (Dewdrop Colosseum) -- main |
| Worldo | `Dungeon3` (Igloo's Basement) -- both, `ySnowA4` (Inside the Igloo) -- both |

## Every NPC

| NPC | Declared | Placed in | Vouched for by |
| --- | --- | --- | --- |
| Bandit Bob | Bandit Bob's Hideout | `zDesertCavernA` | both |
| Bellows | Crystal Basecamp | `ySnowC4` | both |
| Bill Brr | Overpass of Sound | `ySnowC3` | both |
| Blobbo | Cocoa Tunnel | `xSpaceB4` | both |
| Bloo Radley | -- | `uAquaA8`, `uAquaA9` | actor |
| Bort | -- | `GrasslandaTown` | actor |
| Brezy Soul | -- | `vSpiritB4` | main |
| Bubbulyte | Blunder Hills | -- | -- |
| Builder Bird | Blunder Hills | `GrasslandaTown` | actor |
| Bushlyte | Vegetable Patch | `JungleC` | both |
| Cactolyte | Djonnuttown | `zDesertNightD` | actor |
| Capital P | Jelly Cube Bridge | `xSpaceB3`, `xSpaceE1` | actor, both |
| Carpenter Cardinal | Frostbite Towndra | `ySnowaTown` | actor |
| Carpetiem | Slamabam Straightaway | `zDesertMildD` | both |
| Centurion | The Mimic Hole | `zDesertCalmB` | both |
| Clown | YumYum Grotto | `GrasslandaTown`, `zDesertaTown`, `zFishingD` | actor |
| Coastiolyte | Blunder Hills | -- | -- |
| Constructor Crow | YumYum Grotto | `zDesertaTown` | actor |
| Coral Kid | -- | `uAquaA5` | main |
| Coralcave Prince | -- | `uAquaA12` | both |
| Cowbo Jones | YumYum Grotto | `zDesertaTown` | both |
| Crystalswine | Cryo Catacombs | `ySnowC2` | both |
| D. Coral | -- | `uAquaA4` | main |
| Dazey | Hollowed Trunk | `TreeInteriorB` | both |
| Deeps Soul | -- | `uAquaA8` | main |
| Desert Davey | YumYum Grotto | `zDesertaTown` | actor |
| Djonnut | Djonnuttown | `zDesertNightD` | both |
| Dog Bone | -- | `ForestB` | actor |
| Dune Soul | -- | `zDesertNightB` | main |
| Egggulyte | Blunder Hills | -- | -- |
| Eliteus | Outskirts of Fallstar Isle | `xSpaceA4` | both |
| Falloween Pumpkin | Blunder Hills | -- | -- |
| Fishpaste97 | Faraway Piers | `zFishingB` | both |
| Forest Soul | -- | `ForestA` | main |
| Frigid Soul | -- | `ySnowB3` | main |
| Funguy | Winding Willows | `JungleB` | both |
| Game Message | -- | -- | -- |
| Gangster Gus | Heaty Hole | `zDesertCavernB`, `Dungeon2` | actor, both |
| Giftmas Blobulyte | Blunder Hills | -- | -- |
| Glimbo | -- | `uAquaB3` | main |
| Glumlee | Tunnels Entrance | `MininggA` | both |
| Gobo | Outer World Town | `xSpaceaaTown` | both |
| Goldric | Shifty Sandbox | `zDesertMildB` | both |
| Grasslands Gary | Blunder Hills | `GrasslandaTown` | actor |
| Hamish | Froggy Fields | `GrasslandsB` | actor |
| Hoggindaz | Frostbite Towndra | `ySnowaTown` | both |
| Hoov | Picnic Bridgeways | `vSpiritA2` | both |
| Humble Hugh | -- | `uAquaaTown` | actor |
| Iceland Irwin | Frostbite Towndra | `ySnowaTown` | actor |
| Keymaster | -- | `MininggE` | main |
| Krunk | Freefall Caverns | `MininggB` | both |
| Lafu Shi | Spirit Village | `vSpiritaTown` | actor |
| Lava Larry | Magma Rivertown | `wLavaaTown` | actor |
| Legumulyte | Troll Broodnest | `vSpiritB3` | both |
| Lonely Hunter | Snowfield Outskirts | `ySnowA2` | both |
| Loominadi | Up Up Down Down | `zDesertNightB` | actor |
| Lord of the Hunt | Trappers Folly | `ySnowZ1` | both |
| Loveulyte | Blunder Hills | -- | -- |
| Luckulyte | -- | -- | -- |
| Masterius | -- | `vSpiritA4` | both |
| Meel | Secret | `SewerD` | both |
| Minehead | -- | `uAquaB2` | main |
| Monolith | Flamboyant Bayou | `xSpaceC3` | both |
| Mr Pigibank | Blunder Hills | `GrasslandaTown` | actor |
| Muhmuguh | Magma Rivertown | `wLavaaTown` | actor |
| Musselini | -- | `uAquaA6` | main |
| Mutton | Freefall Caverns | `MininggB` | actor |
| Nebula Neddy | Outer World Town | `xSpaceaaTown` | actor |
| Nebulyte | Outer World Town | `xSpaceaaTown` | actor |
| Obol Altar | Encroaching Forest Villas, YumYum Grotto | `zDesertaTown` | actor |
| Oinkin | Donut Drive-In | `xSpaceA3` | both |
| Omar Da Ogar | Deepwater Docks | `zFishingC` | both |
| Oozie Soul | -- | `wLavaB3` | main |
| Papua Piggea | Tucked Away | `ForestC` | both |
| Pet Dog | -- | `GrasslandsF` | main |
| Picnic Stowaway | Froggy Fields | `GrasslandsB` | both |
| Pirate Porkchop | Cracker Jack Lake | `wLavaA4` | both |
| Poigu | Lampar Lake | `wLavaB4` | both |
| Postboy Pablob | YumYum Grotto | `zDesertaTown` | actor |
| Potti | Sleepy Skyline | `vSpiritC1` | both |
| Promotheus | Valley Of The Beans | `GrasslandsC` | both |
| Rift Ripper | The Untraveled Octopath | `xSpaceC2` | both |
| Rocklyte | Froggy Fields | `GrasslandsB` | actor |
| Root Soul | -- | `TreeInteriorD` | main |
| Royal Worm | Wurm Highway | `xSpaceB2` | both |
| Sad Urie | -- | `uAquaA7` | both |
| Scripticus | Blunder Hills | `GrasslandaTown` | both |
| Scubidew | Faraway Piers | `zFishingB` | actor |
| Secretkeeper | Tutorial | `TutorialA` | actor |
| Shuvelle | Mamooooth Mountain | `ySnowB2` | both |
| Slargon | Naut Sake Perimeter | `wLavaA1` | both |
| Snake Jar | The Mimic Hole | `zDesertCalmB` | actor |
| Snootie | -- | `uAquaA3` | both |
| Snouts | The Stache Split | `ySnowA3` | both |
| Speccius | Dessert Dunes | `zDesertCalmC` | both |
| Spirit Sungmin | Spirit Village | `vSpiritaTown` | actor |
| Sprout | The Base Of The Bark | `TreeInteriorA`, `TreeInteriorB` | actor, both |
| Squish Soul | -- | `xSpaceB1` | main |
| Stiltzcho | Jungle Perimeter | `JungleA` | both |
| Sushi Station | -- | `uAquaB4` | main |
| Sussy Gene | Above the Clouds | `vSpiritB4` | actor |
| TP Pete | Rats Nest | `SewerB` | both |
| Telescope | Where The Branches End | `TreeInteriorC` | both |
| The Button | -- | `uAquaB7` | main |
| Tiki Chief | Encroaching Forest Villas | `ForestB`, `ForestBOSS` | both, main |
| Tired Mole | Miner Mole Outskirts | `wLavaB6`, `zFishingD` | actor, both |
| Toadstall | Grandfrog's Backyard | `GrasslandsE`, `Dungeon1`, `ColosseumA` | both, main |
| Toobus Goobus | -- | `uAquaaTown` | actor |
| Town Marble | Blunder Hills | `GrasslandaTown` | actor |
| Tribal Shaman | Bamboo Laboredge | `vSpiritB1` | both |
| Typhoon | Froggy Fields | `GrasslandsB` | actor |
| Unmade Character | -- | -- | -- |
| Walupiggy | YumYum Grotto | `zDesertaTown` | actor |
| Wellington | Sands of Time | `zDesertNightC` | both |
| Whattso | Salty Shores | `zFishingA` | both |
| Woodlin Elder | Edge of the Valley | `vSpiritA5` | both |
| Woodsman | Spore Meadows | `GrasslandsA` | both |
| Worldo | Inside the Igloo | `Dungeon3`, `ySnowA4` | both |
| XxX Cattleprod XxX | The Grandioso Canyon | `zDesertMildA` | both |
| Yondergreen | Signature Slopes | `ySnowB4` | both |
| Zenelith | -- | `uAquaA2` | both |
