import { ClassRollDropsModel } from '../model/classRollDropsModel';
import { GameText } from '../model/gameText';
import { RolledMonsterModel } from '../model/rolledMonsterModel';
import { RolledWorldModel } from '../model/rolledWorldModel';

export class ClassRollDropsBase { constructor(public index: number, public data: ClassRollDropsModel) { } }



export const initClassRollDropsRepo = () => {
    return [    
        new ClassRollDropsBase(0, <ClassRollDropsModel>{
            "chance": 0.25,
            "most": 2,
            "worlds": [
                {
                    "world": "Hyperion Nebula",
                    "monsters": [
                        {
                            "id": "riftAll",
                            "name": new GameText("The Rift"),
                            "area": new GameText("The_Rift"),
                            "hp": 1000,
                            "coins": 6000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 2513.831276638858
                        },
                        {
                            "id": "mushP",
                            "name": new GameText("Purp Mushroom"),
                            "area": new GameText("Spaceway_Raceway"),
                            "hp": 800000,
                            "coins": 1100,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 460.85737231987093
                        },
                        {
                            "id": "w4a2",
                            "name": new GameText("TV"),
                            "area": new GameText("TV_Outpost"),
                            "hp": 1000000,
                            "coins": 1260,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 533.1022601218283
                        },
                        {
                            "id": "w4a3",
                            "name": new GameText("Donut"),
                            "area": new GameText("Donut_Drive-In"),
                            "hp": 1200000,
                            "coins": 1430,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 608.6878085819541
                        },
                        {
                            "id": "demonP",
                            "name": new GameText("Demon Genie"),
                            "area": new GameText("Outskirts_of_Fallstar_Isle"),
                            "hp": 1600000,
                            "coins": 1660,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 709.3350263351751
                        },
                        {
                            "id": "w4b2",
                            "name": new GameText("Soda Can"),
                            "area": new GameText("Mountainous_Deugh"),
                            "hp": 2100000,
                            "coins": 1850,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 550.9886503559298
                        },
                        {
                            "id": "w4b1",
                            "name": new GameText("Flying Worm"),
                            "area": new GameText("Wurm_Highway"),
                            "hp": 2500000,
                            "coins": 2100,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 661.412369511734
                        },
                        {
                            "id": "w4b3",
                            "name": new GameText("Gelatinous Cuboid"),
                            "area": new GameText("Jelly_Cube_Bridge"),
                            "hp": 3000000,
                            "coins": 2300,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 981.8370356078509
                        },
                        {
                            "id": "w4b4",
                            "name": new GameText("Choccie"),
                            "area": new GameText("Cocoa_Tunnel"),
                            "hp": 4000000,
                            "coins": 2500,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 834.0333567371093
                        },
                        {
                            "id": "w4b5",
                            "name": new GameText("Biggole Wurm"),
                            "area": new GameText("Standstill_Plains"),
                            "hp": 6000000,
                            "coins": 2700,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 1147.7889554251885
                        },
                        {
                            "id": "w4c1",
                            "name": new GameText("Clammie"),
                            "area": new GameText("Shelled_Shores"),
                            "hp": 8000000,
                            "coins": 3100,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 1387.4761432599869
                        },
                        {
                            "id": "w4c2",
                            "name": new GameText("Octodar"),
                            "area": new GameText("The_Untraveled_Octopath"),
                            "hp": 11000000,
                            "coins": 3500,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 1547.6089759565268
                        },
                        {
                            "id": "w4c3",
                            "name": new GameText("Flombeige"),
                            "area": new GameText("Flamboyant_Bayou"),
                            "hp": 15000000,
                            "coins": 4500,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 1651.0985655010288
                        },
                        {
                            "id": "w4c4",
                            "name": new GameText("Stilted Seeker"),
                            "area": new GameText("Enclave_of_Eyes"),
                            "hp": 20000000,
                            "coins": 5000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 2060.686003034505
                        }
                    ]
                },
                {
                    "world": "Blunder Hills",
                    "monsters": [
                        {
                            "id": "mushG",
                            "name": new GameText("Green Mushroom"),
                            "area": new GameText("Spore_Meadows"),
                            "hp": 32,
                            "coins": 5,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 4.256699612603923
                        },
                        {
                            "id": "frogG",
                            "name": new GameText("Frog"),
                            "area": new GameText("Froggy_Fields"),
                            "hp": 120,
                            "coins": 35,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 24.52794930585214
                        },
                        {
                            "id": "beanG",
                            "name": new GameText("Bored Bean"),
                            "area": new GameText("Valley_Of_The_Beans"),
                            "hp": 300,
                            "coins": 70,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 45.770771834204766
                        },
                        {
                            "id": "slimeG",
                            "name": new GameText("Slime"),
                            "area": new GameText("Jungle_Perimeter"),
                            "hp": 500,
                            "coins": 110,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 68.74694706360835
                        },
                        {
                            "id": "snakeG",
                            "name": new GameText("Baby Boa"),
                            "area": new GameText("Winding_Willows"),
                            "hp": 800,
                            "coins": 150,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 90.88289091276846
                        },
                        {
                            "id": "carrotO",
                            "name": new GameText("Carrotman"),
                            "area": new GameText("Vegetable_Patch"),
                            "hp": 1500,
                            "coins": 200,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 8.654727864164496
                        },
                        {
                            "id": "goblinG",
                            "name": new GameText("Glublin"),
                            "area": new GameText("Forest_Outskirts"),
                            "hp": 2500,
                            "coins": 250,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 40.438668882841924
                        },
                        {
                            "id": "plank",
                            "name": new GameText("Wode Board"),
                            "area": new GameText("Encroaching_Forest_Villas"),
                            "hp": 3500,
                            "coins": 290,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 164.49708187435644
                        },
                        {
                            "id": "frogBIG",
                            "name": new GameText("Gigafrog"),
                            "area": new GameText("Tucked_Away"),
                            "hp": 4500,
                            "coins": 350,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 194.83242673524197
                        },
                        {
                            "id": "branch",
                            "name": new GameText("Walking Stick"),
                            "area": new GameText("The_Base_Of_The_Bark"),
                            "hp": 4500,
                            "coins": 270,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 154.25078672529273
                        },
                        {
                            "id": "acorn",
                            "name": new GameText("Nutto"),
                            "area": new GameText("Hollowed_Trunk"),
                            "hp": 10000,
                            "coins": 300,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 69.30916726276376
                        },
                        {
                            "id": "mushW",
                            "name": new GameText("Wood Mushroom"),
                            "area": new GameText("Where_the_Branches_End"),
                            "hp": 30000,
                            "coins": 440,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 239.3907739644523
                        },
                        {
                            "id": "poopSmall",
                            "name": new GameText("Poop"),
                            "area": new GameText("Ploppy_Sewers"),
                            "hp": 15000,
                            "coins": 480,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 165.00750215191806
                        },
                        {
                            "id": "ratB",
                            "name": new GameText("Rat"),
                            "area": new GameText("Rats_Nest"),
                            "hp": 50000,
                            "coins": 550,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 292.63510293336407
                        },
                        {
                            "id": "poopD",
                            "name": new GameText("Boop"),
                            "area": new GameText("Meel's_Crypt"),
                            "hp": 700000,
                            "coins": 1,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 1
                        },
                        {
                            "id": "mushR",
                            "name": new GameText("Red Mushroom"),
                            "area": new GameText("Birch_Enclave"),
                            "hp": 1000,
                            "coins": 15,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 11.44147808674014
                        }
                    ]
                },
                {
                    "world": "Yum-Yum Desert",
                    "monsters": [
                        {
                            "id": "jarSand",
                            "name": new GameText("Sandy Pot"),
                            "area": new GameText("Jar_Bridge"),
                            "hp": 5000,
                            "coins": 310,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 74.90431440274533
                        },
                        {
                            "id": "mimicA",
                            "name": new GameText("Mimic"),
                            "area": new GameText("The_Mimic_Hole"),
                            "hp": 9000,
                            "coins": 350,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 194.83242673524197
                        },
                        {
                            "id": "crabcake",
                            "name": new GameText("Crabcake"),
                            "area": new GameText("Dessert_Dunes"),
                            "hp": 13000,
                            "coins": 380,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 209.7998807258369
                        },
                        {
                            "id": "coconut",
                            "name": new GameText("Mafioso"),
                            "area": new GameText("The_Grandioso_Canyon"),
                            "hp": 18000,
                            "coins": 400,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 219.71210866122357
                        },
                        {
                            "id": "sandcastle",
                            "name": new GameText("Sand Castle"),
                            "area": new GameText("Shifty_Sandbox"),
                            "hp": 24000,
                            "coins": 430,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 139.25645596543924
                        },
                        {
                            "id": "pincermin",
                            "name": new GameText("Pincermin"),
                            "area": new GameText("Pincer_Plateau"),
                            "hp": 30000,
                            "coins": 460,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 154.76486092689757
                        },
                        {
                            "id": "potato",
                            "name": new GameText("Mashed Potato"),
                            "area": new GameText("Slamabam_Straightaway"),
                            "hp": 38000,
                            "coins": 490,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 263.74028552894293
                        },
                        {
                            "id": "steak",
                            "name": new GameText("Tyson"),
                            "area": new GameText("The_Ring"),
                            "hp": 47000,
                            "coins": 520,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 185.28710441149465
                        },
                        {
                            "id": "moonman",
                            "name": new GameText("Moonmoon"),
                            "area": new GameText("Up_Up_Down_Down"),
                            "hp": 55000,
                            "coins": 555,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 295.02830543730704
                        },
                        {
                            "id": "sandgiant",
                            "name": new GameText("Sand Giant"),
                            "area": new GameText("Sands_of_Time"),
                            "hp": 70000,
                            "coins": 610,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 321.2157646830756
                        },
                        {
                            "id": "snailZ",
                            "name": new GameText("Snelbie"),
                            "area": new GameText("Djonnuttown"),
                            "hp": 70000,
                            "coins": 670,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 349.51621000159247
                        }
                    ]
                },
                {
                    "world": "Frostbite Tundra",
                    "monsters": [
                        {
                            "id": "sheep",
                            "name": new GameText("Sheepie"),
                            "area": new GameText("Steep_Sheep_Ledge"),
                            "hp": 90000,
                            "coins": 730,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 288.3218384904108
                        },
                        {
                            "id": "flake",
                            "name": new GameText("Frost Flake"),
                            "area": new GameText("Snowfield_Outskirts"),
                            "hp": 110000,
                            "coins": 770,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 307.43868874356724
                        },
                        {
                            "id": "stache",
                            "name": new GameText("Sir Stache"),
                            "area": new GameText("The_Stache_Split"),
                            "hp": 130000,
                            "coins": 800,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 40.438668882841924
                        },
                        {
                            "id": "ram",
                            "name": new GameText("Dedotated Ram"),
                            "area": new GameText("Wam_Wonderland"),
                            "hp": 2000000,
                            "coins": 1500,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 639.5027590445644
                        },
                        {
                            "id": "bloque",
                            "name": new GameText("Bloque"),
                            "area": new GameText("Refrigeration_Station"),
                            "hp": 150000,
                            "coins": 830,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 423.8091053888477
                        },
                        {
                            "id": "mamoth",
                            "name": new GameText("Mamooth"),
                            "area": new GameText("Mamooooth_Mountain"),
                            "hp": 175000,
                            "coins": 865,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 77.68434183312323
                        },
                        {
                            "id": "snowball",
                            "name": new GameText("Snowman"),
                            "area": new GameText("Rollin'_Tundra"),
                            "hp": 200000,
                            "coins": 870,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 80.45335623826709
                        },
                        {
                            "id": "penguin",
                            "name": new GameText("Penguin"),
                            "area": new GameText("Signature_Slopes"),
                            "hp": 230000,
                            "coins": 880,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 85.96015726964083
                        },
                        {
                            "id": "thermostat",
                            "name": new GameText("Thermister"),
                            "area": new GameText("Thermonuclear_Climb"),
                            "hp": 260000,
                            "coins": 920,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 378.0294542101645
                        },
                        {
                            "id": "glass",
                            "name": new GameText("Quenchie"),
                            "area": new GameText("Waterlogged_Entrance"),
                            "hp": 290000,
                            "coins": 955,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 126.18518711065896
                        },
                        {
                            "id": "snakeB",
                            "name": new GameText("Cryosnake"),
                            "area": new GameText("Cryo_Catacombs"),
                            "hp": 330000,
                            "coins": 985,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 494.41610332084423
                        },
                        {
                            "id": "speaker",
                            "name": new GameText("Bop Box"),
                            "area": new GameText("Overpass_of_Sound"),
                            "hp": 400000,
                            "coins": 1020,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 424.2686297591997
                        },
                        {
                            "id": "eye",
                            "name": new GameText("Neyeptune"),
                            "area": new GameText("Crystal_Basecamp"),
                            "hp": 500000,
                            "coins": 1075,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 534.8938663199555
                        },
                        {
                            "id": "skele2",
                            "name": new GameText("Bloodbone"),
                            "area": new GameText("Hell_Hath_Frozen_Over"),
                            "hp": 10000000,
                            "coins": 2500,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 834.0333567371093
                        }
                    ]
                },
                {
                    "world": "Smolderin' Plateau",
                    "monsters": [
                        {
                            "id": "w5a1",
                            "name": new GameText("Suggma"),
                            "area": new GameText("Naut_Sake_Perimeter"),
                            "hp": 25000000,
                            "coins": 6000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 2513.831276638858
                        },
                        {
                            "id": "w5a2",
                            "name": new GameText("Maccie"),
                            "area": new GameText("Niagrilled_Falls"),
                            "hp": 35000000,
                            "coins": 7000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 1468.1856395930993
                        },
                        {
                            "id": "w5a3",
                            "name": new GameText("Mister Brightside"),
                            "area": new GameText("The_Killer_Roundabout"),
                            "hp": 60000000,
                            "coins": 8500,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 3169.026822776077
                        },
                        {
                            "id": "w5a4",
                            "name": new GameText("Cheese Nub"),
                            "area": new GameText("Cracker_Jack_Lake"),
                            "hp": 90000000,
                            "coins": 10000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 3715.2846716719387
                        },
                        {
                            "id": "w5a5",
                            "name": new GameText("Stiltmole"),
                            "area": new GameText("The_Great_Molehill"),
                            "hp": 130000000,
                            "coins": 12500,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 4866.525593452168
                        },
                        {
                            "id": "w5b1",
                            "name": new GameText("Molti"),
                            "area": new GameText("Erruption_River"),
                            "hp": 200000000,
                            "coins": 15000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 4444.3186282887955
                        },
                        {
                            "id": "w5b2",
                            "name": new GameText("Purgatory Stalker"),
                            "area": new GameText("Mount_Doomish"),
                            "hp": 300000000,
                            "coins": 17000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 6353.8095537785985
                        },
                        {
                            "id": "w5b3",
                            "name": new GameText("Citringe"),
                            "area": new GameText("OJ_Bay"),
                            "hp": 420000000,
                            "coins": 19000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 5837.781469276245
                        },
                        {
                            "id": "w5b4",
                            "name": new GameText("Lampar"),
                            "area": new GameText("Lampar_Lake"),
                            "hp": 600000000,
                            "coins": 22000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 8094.320801287036
                        },
                        {
                            "id": "w5b5",
                            "name": new GameText("Fire Spirit"),
                            "area": new GameText("Spitfire_River"),
                            "hp": 720000000,
                            "coins": 25000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 9019.445565982383
                        },
                        {
                            "id": "w5b6",
                            "name": new GameText("Biggole Mole"),
                            "area": new GameText("Miner_Mole_Outskirts"),
                            "hp": 900000000,
                            "coins": 29000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 10140.719560333257
                        },
                        {
                            "id": "w5c1",
                            "name": new GameText("Crawler"),
                            "area": new GameText("Crawly_Catacombs"),
                            "hp": 1200000000,
                            "coins": 36000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 12549.16425338646
                        },
                        {
                            "id": "w5c2",
                            "name": new GameText("Tremor Wurm"),
                            "area": new GameText("The_Worm_Nest"),
                            "hp": 1500000000,
                            "coins": 50000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 15813.62128566047
                        }
                    ]
                },
                {
                    "world": "Spirited Valley",
                    "monsters": [
                        {
                            "id": "w6a1",
                            "name": new GameText("Sprout Spirit"),
                            "area": new GameText("Gooble_Goop_Creek"),
                            "hp": 3000000000,
                            "coins": 65000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 20357.32936747176
                        },
                        {
                            "id": "w6a2",
                            "name": new GameText("Ricecake"),
                            "area": new GameText("Picnic_Bridgeways"),
                            "hp": 4500000000,
                            "coins": 72000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 23311.31222517366
                        },
                        {
                            "id": "w6a3",
                            "name": new GameText("River Spirit"),
                            "area": new GameText("Irrigation_Station"),
                            "hp": 7000000000,
                            "coins": 80000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 25653.911523935007
                        },
                        {
                            "id": "w6a4",
                            "name": new GameText("Baby Troll"),
                            "area": new GameText("Troll_Playground"),
                            "hp": 20000000000,
                            "coins": 89000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 28474.165567370976
                        },
                        {
                            "id": "w6a5",
                            "name": new GameText("Woodlin Spirit"),
                            "area": new GameText("Edge_of_the_Valley"),
                            "hp": 42000000000,
                            "coins": 98500,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 31195.547161956474
                        },
                        {
                            "id": "w6b1",
                            "name": new GameText("Bamboo Spirit"),
                            "area": new GameText("Bamboo_Laboredge"),
                            "hp": 130000000000,
                            "coins": 130000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 39840.13123001069
                        },
                        {
                            "id": "w6b2",
                            "name": new GameText("Lantern Spirit"),
                            "area": new GameText("Lightway_Path"),
                            "hp": 250000000000,
                            "coins": 145000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 43977.85515021547
                        },
                        {
                            "id": "w6b3",
                            "name": new GameText("Mama Troll"),
                            "area": new GameText("Troll_Broodnest"),
                            "hp": 370000000000,
                            "coins": 160000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 48222.08699017827
                        },
                        {
                            "id": "w6b4",
                            "name": new GameText("Leek Spirit"),
                            "area": new GameText("Above_the_Clouds"),
                            "hp": 610000000000,
                            "coins": 175000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 52277.14739969338
                        },
                        {
                            "id": "w6c1",
                            "name": new GameText("Ceramic Spirit"),
                            "area": new GameText("Sleepy_Skyline"),
                            "hp": 1250000000000,
                            "coins": 200000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 58027.01906739529
                        },
                        {
                            "id": "w6c2",
                            "name": new GameText("Skydoggie Spirit"),
                            "area": new GameText("Dozey_Dogpark"),
                            "hp": 1600000000000,
                            "coins": 230000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 66726.31850534715
                        },
                        {
                            "id": "w6d1",
                            "name": new GameText("Royal Egg"),
                            "area": new GameText("Yolkrock_Basin"),
                            "hp": 3000000000000,
                            "coins": 350000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 97647.52497632414
                        },
                        {
                            "id": "w6d2",
                            "name": new GameText("Minichief Spirit"),
                            "area": new GameText("Chieftain_Stairway"),
                            "hp": 5500000000000,
                            "coins": 400000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 110070.07561445062
                        },
                        {
                            "id": "w6d3",
                            "name": new GameText("Samurai Guardian"),
                            "area": new GameText("Emperor's_Castle_Doorstep"),
                            "hp": 10000000000000,
                            "coins": 500000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 134429.59122965802
                        }
                    ]
                },
                {
                    "world": "Shimmerfin Deep",
                    "monsters": [
                        {
                            "id": "w7a1",
                            "name": new GameText("Equinox Broadbass"),
                            "area": new GameText("Refraction_Bend"),
                            "hp": 70000000000000,
                            "coins": 1100000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 273686.52579684183
                        },
                        {
                            "id": "w7a2",
                            "name": new GameText("Doodlefish"),
                            "area": new GameText("Doodle_Reef"),
                            "hp": 1000000000000000,
                            "coins": 1600000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 382651.400460568
                        },
                        {
                            "id": "w7a3",
                            "name": new GameText("Eamsy Earl"),
                            "area": new GameText("Seaweed_Street"),
                            "hp": 25000000000000000,
                            "coins": 2500000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 572988.6347480821
                        },
                        {
                            "id": "w7a4",
                            "name": new GameText("Shellslug"),
                            "area": new GameText("Barnacle_Curb"),
                            "hp": 1000000000000000000,
                            "coins": 3500000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 775604.1651001419
                        },
                        {
                            "id": "w7a5",
                            "name": new GameText("Balloonfish"),
                            "area": new GameText("Balloon_Bay"),
                            "hp": 25000000000000000000,
                            "coins": 4700000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 1011175.6666474779
                        },
                        {
                            "id": "w7a6",
                            "name": new GameText("Noble Clam"),
                            "area": new GameText("The_Clamworks"),
                            "hp": 1000000000000000000,
                            "coins": 7000000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 1446710.5121724664
                        },
                        {
                            "id": "w7a7",
                            "name": new GameText("Litterfish"),
                            "area": new GameText("Plastic_Basin"),
                            "hp": 3000000000000000000000,
                            "coins": 10000000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 1995129.6095819538
                        },
                        {
                            "id": "w7a8",
                            "name": new GameText("Pufferblob"),
                            "area": new GameText("Puffpuff_Overpass"),
                            "hp": 20000000000000000000000,
                            "coins": 13000000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 2526639.8089043857
                        },
                        {
                            "id": "w7a10",
                            "name": new GameText("Spearfish"),
                            "area": new GameText("Middle_of_Nowhere"),
                            "hp": 99999999999999991611392,
                            "coins": 25300000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 4600505.445974603
                        },
                        {
                            "id": "w7a9",
                            "name": new GameText("Demonblub"),
                            "area": new GameText("Pinpoint_Summit"),
                            "hp": 499999999999999991611392,
                            "coins": 17000000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 3216619.450314003
                        },
                        {
                            "id": "w7a11",
                            "name": new GameText("Coralcave Crab"),
                            "area": new GameText("Coralcave_Outskirts"),
                            "hp": 2999999999999999949668352,
                            "coins": 35000000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 6161142.305412483
                        },
                        {
                            "id": "w7a12",
                            "name": new GameText("Coralcave Guardian"),
                            "area": new GameText("Coralcave_Perimeter"),
                            "hp": 100000000000000004764729344,
                            "coins": 50000000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 8492666.824684871
                        },
                        {
                            "id": "w7b1",
                            "name": new GameText("Trench Fish"),
                            "area": new GameText("Deep_End_of_the_Koipond"),
                            "hp": 5000000000000000000000,
                            "coins": 12500000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 2438910.722708084
                        },
                        {
                            "id": "w7b2",
                            "name": new GameText("Boomy Mine"),
                            "area": new GameText("Minefield"),
                            "hp": 399999999999999966445568,
                            "coins": 35000000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 6161142.305412483
                        },
                        {
                            "id": "w7b3",
                            "name": new GameText("Pirate Underling"),
                            "area": new GameText("Pirate_Upper_Deck"),
                            "hp": 20000000000000001811939328,
                            "coins": 50000000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 8492666.824684871
                        },
                        {
                            "id": "w7b4",
                            "name": new GameText("Eggroll"),
                            "area": new GameText("Sushi_Perimeter"),
                            "hp": 400000000000000019058917376,
                            "coins": 70000000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 11497098.073005984
                        },
                        {
                            "id": "w7b5",
                            "name": new GameText("Jellofish"),
                            "area": new GameText("Jellofish_Fields"),
                            "hp": 1000000000000000013287555072,
                            "coins": 150000000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 22828243.39211143
                        },
                        {
                            "id": "w7b6",
                            "name": new GameText("Kelpfish"),
                            "area": new GameText("Where_the_Kelp_Meets_Trench"),
                            "hp": 19999999999999999166239473664,
                            "coins": 250000000,
                            "item": {
                                "id": "Bone3",
                                "name": "Bone3"
                            },
                            "quantity": 36152657.309785254
                        },
                        {
                            "id": "w7b7",
                            "name": new GameText("Mantaray"),
                            "area": new GameText("Trench_Precipice"),
                            "hp": 500000000000000009942312419328,
                            "coins": 600000000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 79494236.75601165
                        },
                        {
                            "id": "w7b8",
                            "name": new GameText("Glowfish"),
                            "area": new GameText("The_Glowing_Underbelly"),
                            "hp": 9999999999999999635896294965248,
                            "coins": 2500000000,
                            "item": {
                                "id": "Bone0",
                                "name": "Bone0"
                            },
                            "quantity": 287174588.7492589
                        },
                        {
                            "id": "w7b9",
                            "name": new GameText("Ancientfish"),
                            "area": new GameText("Ancient_Fissure"),
                            "hp": 499999999999999972787615493521408,
                            "coins": 3500000000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 388741779.9059122
                        },
                        {
                            "id": "w7b10",
                            "name": new GameText("Magni Pufferfin"),
                            "area": new GameText("Molten_Edge"),
                            "hp": 1999999999999999891150461974085632,
                            "coins": 5000000000,
                            "item": {
                                "id": "Bone1",
                                "name": "Bone1"
                            },
                            "quantity": 535886713.0372802
                        },
                        {
                            "id": "w7b11",
                            "name": new GameText("Pirate Deckhand"),
                            "area": new GameText("Pirate_Mess_Hall"),
                            "hp": 4999999999999999817948147482624,
                            "coins": 500000000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 67464052.64286937
                        },
                        {
                            "id": "w7b12",
                            "name": new GameText("Dreadnaught Captain"),
                            "area": new GameText("Dreadnaught_Chamber"),
                            "hp": 749999999999999959181423240282112,
                            "coins": 2000000000,
                            "item": {
                                "id": "Bone2",
                                "name": "Bone2"
                            },
                            "quantity": 234923710.49369657
                        }
                    ]
                }
            ],
            "unplaced": [
                {
                    "id": "ForgeA",
                    "name": new GameText("Fire Forge"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "ForgeB",
                    "name": new GameText("Cinder Forge"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "Bandit_Bob",
                    "name": new GameText("Bandit Bob"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "SoulCard1",
                    "name": new GameText("Forest Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard2",
                    "name": new GameText("Dune Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard3",
                    "name": new GameText("Rooted Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard4",
                    "name": new GameText("Frigid Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard5",
                    "name": new GameText("Squishy Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard6",
                    "name": new GameText("Oozie Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard7",
                    "name": new GameText("Breezy Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SoulCard8",
                    "name": new GameText("Deepsea Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard1",
                    "name": new GameText("Froge"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard2",
                    "name": new GameText("Crabbo"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard3",
                    "name": new GameText("Scorpie"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard4",
                    "name": new GameText("Mousey"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard5",
                    "name": new GameText("Owlio"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard6",
                    "name": new GameText("Pingy"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard7",
                    "name": new GameText("Bunny"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard8",
                    "name": new GameText("Dung Beat"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard9",
                    "name": new GameText("Honker"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard10",
                    "name": new GameText("Blobfish"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "CritterCard11",
                    "name": new GameText("Tuttle"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "rift1",
                    "name": new GameText("Rift Spooker"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 2513.831276638858
                },
                {
                    "id": "rift2",
                    "name": new GameText("Rift Slug"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 2513.831276638858
                },
                {
                    "id": "rift3",
                    "name": new GameText("Rift Jocund"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 2513.831276638858
                },
                {
                    "id": "rift4",
                    "name": new GameText("Rift Hivemind"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 2513.831276638858
                },
                {
                    "id": "rift5",
                    "name": new GameText("Rift Stalker"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 2513.831276638858
                },
                {
                    "id": "frogP",
                    "name": new GameText("Poisonic Frog"),
                    "area": undefined,
                    "hp": 50,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "frogNest",
                    "name": new GameText("Frog Nest"),
                    "area": undefined,
                    "hp": 3000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "frogD",
                    "name": new GameText("Globohopper"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "frogY",
                    "name": new GameText("King Frog"),
                    "area": undefined,
                    "hp": 2500,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "frogR",
                    "name": new GameText("Lava Slimer"),
                    "area": undefined,
                    "hp": 2500,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "frogW",
                    "name": new GameText("Chromatium Frog"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "frogGG",
                    "name": new GameText("Eldritch Croaker"),
                    "area": undefined,
                    "hp": 20000,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "frogGR",
                    "name": new GameText("Grandfrogger"),
                    "area": undefined,
                    "hp": 700,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "frogGR2",
                    "name": new GameText("Rotting Grandfrogger"),
                    "area": undefined,
                    "hp": 17500,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "frogGR3",
                    "name": new GameText("Forlorn Grandfrogger"),
                    "area": undefined,
                    "hp": 350000,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "frogGR4",
                    "name": new GameText("Vengeful Grandfrogger"),
                    "area": undefined,
                    "hp": 1400000,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "Meteor",
                    "name": new GameText("Fallen Meteor"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "rocky",
                    "name": new GameText("Grumblo"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "cactus",
                    "name": new GameText("Cactopunk"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "totem",
                    "name": new GameText("Lazlo"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "target",
                    "name": new GameText("Target"),
                    "area": undefined,
                    "hp": 18500,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "steakR",
                    "name": new GameText("Beefie"),
                    "area": undefined,
                    "hp": 23000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "potatoB",
                    "name": new GameText("Crescent Spud"),
                    "area": undefined,
                    "hp": 18500,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "snakeZ",
                    "name": new GameText("Snakenhotep"),
                    "area": undefined,
                    "hp": 1750,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "snakeZ2",
                    "name": new GameText("Enraged Snakenhotep"),
                    "area": undefined,
                    "hp": 12250,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "snakeZ3",
                    "name": new GameText("Inevitable Snakenhotep"),
                    "area": undefined,
                    "hp": 1750000,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "iceknight",
                    "name": new GameText("Ice Guard"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "iceBossZ",
                    "name": new GameText("Glaciaxus"),
                    "area": undefined,
                    "hp": 2800,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "iceBossZ2",
                    "name": new GameText("Golden Glaciaxus"),
                    "area": undefined,
                    "hp": 66000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "iceBossZ3",
                    "name": new GameText("Caustic Glaciaxus"),
                    "area": undefined,
                    "hp": 4480000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "rockG",
                    "name": new GameText("Healing Rune"),
                    "area": undefined,
                    "hp": 1600,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "rockB",
                    "name": new GameText("Shielding Rune"),
                    "area": undefined,
                    "hp": 2500,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "rockS",
                    "name": new GameText("Skeleton Rune"),
                    "area": undefined,
                    "hp": 20000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Iceball",
                    "name": new GameText("Ice Ball"),
                    "area": undefined,
                    "hp": 200000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "caveA",
                    "name": new GameText("Demon Hound"),
                    "area": undefined,
                    "hp": 25000000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "caveB",
                    "name": new GameText("Gloomie Mushroom"),
                    "area": undefined,
                    "hp": 2500000000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "caveC",
                    "name": new GameText("Ancient Golem"),
                    "area": undefined,
                    "hp": 30000000000000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "caveD",
                    "name": new GameText("Crystal Glunko"),
                    "area": undefined,
                    "hp": 10000000000000000000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "reindeer",
                    "name": new GameText("Spirit Reindeer"),
                    "area": undefined,
                    "hp": 500000000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "w7c3",
                    "name": new GameText("Guppy"),
                    "area": undefined,
                    "hp": 2000000000000000084841274748035923968,
                    "coins": 5000000000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 535886713.0372802
                },
                {
                    "id": "w7d1",
                    "name": new GameText("RIP Tide"),
                    "area": undefined,
                    "hp": 10000000000000,
                    "coins": 65000,
                    "item": {
                        "id": "Bone3",
                        "name": "Bone3"
                    },
                    "quantity": 20357.32936747176
                },
                {
                    "id": "shovelR",
                    "name": new GameText("Dig Doug"),
                    "area": undefined,
                    "hp": 14000,
                    "coins": 220,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 128.28633935556206
                },
                {
                    "id": "skele",
                    "name": new GameText("Xylobone"),
                    "area": undefined,
                    "hp": 200000,
                    "coins": 100,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 63.09573444801933
                },
                {
                    "id": "poopBig",
                    "name": new GameText("Dr Defecaus"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "babayaga",
                    "name": new GameText("Baba Yaga"),
                    "area": undefined,
                    "hp": 150000,
                    "coins": 800,
                    "item": {
                        "id": "Bone2",
                        "name": "Bone2"
                    },
                    "quantity": 40.438668882841924
                },
                {
                    "id": "slimeB",
                    "name": new GameText("Glunko The Massive"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 500,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 268.5795883818439
                },
                {
                    "id": "babaHour",
                    "name": new GameText("Biggie Hours"),
                    "area": undefined,
                    "hp": 800000,
                    "coins": 3000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1347.1288257976296
                },
                {
                    "id": "babaMummy",
                    "name": new GameText("King Doot"),
                    "area": undefined,
                    "hp": 3000000,
                    "coins": 7500,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 3003.164388961496
                },
                {
                    "id": "mini3a",
                    "name": new GameText("Dilapidated Slush"),
                    "area": undefined,
                    "hp": 12500000,
                    "coins": 13000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 4975.362495079193
                },
                {
                    "id": "mini4a",
                    "name": new GameText("Mutated Mush"),
                    "area": undefined,
                    "hp": 120000000,
                    "coins": 25000,
                    "item": {
                        "id": "Bone1",
                        "name": "Bone1"
                    },
                    "quantity": 9019.445565982383
                },
                {
                    "id": "mini5a",
                    "name": new GameText("Domeo Magmus"),
                    "area": undefined,
                    "hp": 1000000000,
                    "coins": 20000,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 7428.942485875673
                },
                {
                    "id": "mini6a",
                    "name": new GameText("Demented Spiritlord"),
                    "area": undefined,
                    "hp": 25000000000000,
                    "coins": 100000,
                    "item": {
                        "id": "Bone3",
                        "name": "Bone3"
                    },
                    "quantity": 30568.04874458869
                },
                {
                    "id": "xmasEvent",
                    "name": new GameText("Giftmas Blobulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 10,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 7.943282347242816
                },
                {
                    "id": "xmasEvent2",
                    "name": new GameText("Meaning of Giftmas"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 10,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 7.943282347242816
                },
                {
                    "id": "xmasEvent3",
                    "name": new GameText("Golden Giftmas Box"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 10,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 7.943282347242816
                },
                {
                    "id": "xmasEvent4",
                    "name": new GameText("Big Ol Giftmas Box"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "loveEvent",
                    "name": new GameText("Loveulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "loveEvent2",
                    "name": new GameText("Chocco Box"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "loveEvent3",
                    "name": new GameText("Giant Rose"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "EasterEvent1",
                    "name": new GameText("Egggulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "EasterEvent2",
                    "name": new GameText("Egg Capsule"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "SummerEvent1",
                    "name": new GameText("Coastiolyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "SummerEvent2",
                    "name": new GameText("Summer Spirit"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "springEvent1",
                    "name": new GameText("Bubbulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "springEvent2",
                    "name": new GameText("Spring Splendor"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "fallEvent1",
                    "name": new GameText("Halloween Pumpkin"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "anni4Event1",
                    "name": new GameText("IdleOn 4th Anniversary"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "cropfallEvent1",
                    "name": new GameText("Bort The Cornhusk"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "luckEvent1",
                    "name": new GameText("Luckulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "luckEvent2",
                    "name": new GameText("Potluck"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "anni5Event1",
                    "name": new GameText("IdleOn 5th Anniversary"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "fallEvent2",
                    "name": new GameText("Halloween Grave"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "xmasEvent5",
                    "name": new GameText("Giftmas Snowman Friend"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "ghost",
                    "name": new GameText("Ghost"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 10,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 7.943282347242816
                },
                {
                    "id": "slimeR",
                    "name": new GameText("Valenslime"),
                    "area": undefined,
                    "hp": 500,
                    "coins": 10,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 7.943282347242816
                },
                {
                    "id": "sheepB",
                    "name": new GameText("Floofie"),
                    "area": undefined,
                    "hp": 300,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "snakeY",
                    "name": new GameText("Shell Snake"),
                    "area": undefined,
                    "hp": 170,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "crabcakeB",
                    "name": new GameText("Mr Blueberry"),
                    "area": undefined,
                    "hp": 500,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "shovelY",
                    "name": new GameText("Plasti Doug"),
                    "area": undefined,
                    "hp": 14000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "fm_rat",
                    "name": new GameText("Verminous"),
                    "area": undefined,
                    "hp": 100000,
                    "coins": 69,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 45.181867919765544
                },
                {
                    "id": "Fish1",
                    "name": new GameText("Goldfish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish2",
                    "name": new GameText("Hermit Can"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish3",
                    "name": new GameText("Jellyfish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish4",
                    "name": new GameText("Bloach"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish5",
                    "name": new GameText("Skelefish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish6",
                    "name": new GameText("Shark"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish7",
                    "name": new GameText("Manta Ray"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish8",
                    "name": new GameText("Kraken"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish9",
                    "name": new GameText("Icefish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish10",
                    "name": new GameText("Shellfish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish11",
                    "name": new GameText("Jumbo Shrimp"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish12",
                    "name": new GameText("Caulifish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish13",
                    "name": new GameText("Equinox Fish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "Fish14",
                    "name": new GameText("Trench Fish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest1",
                    "name": new GameText("Fly Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest2",
                    "name": new GameText("Butterfly Bar"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest3",
                    "name": new GameText("Sentient Bowl"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest4",
                    "name": new GameText("Grocery Bag"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest5",
                    "name": new GameText("Snowden"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest6",
                    "name": new GameText("Icicle Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest7",
                    "name": new GameText("Bee Hive"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest8",
                    "name": new GameText("Fairy Hovel"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest9",
                    "name": new GameText("Scarab Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest10",
                    "name": new GameText("Mote Hovel"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest11",
                    "name": new GameText("Equinox Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest12",
                    "name": new GameText("Ladybug Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest13",
                    "name": new GameText("Firefly Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest14",
                    "name": new GameText("Fractal Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BugNest15",
                    "name": new GameText("Litter Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "BossPart",
                    "name": new GameText("Error"),
                    "area": undefined,
                    "hp": 69420,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "EfauntArm",
                    "name": new GameText("Error"),
                    "area": undefined,
                    "hp": 69420,
                    "coins": 1,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard0",
                    "name": new GameText("Fearful Tunnel"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard1",
                    "name": new GameText("Decaying Crevasse"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard2",
                    "name": new GameText("Buried Church"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard3",
                    "name": new GameText("One Way Opening"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard4",
                    "name": new GameText("Plunder Cranny"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard5",
                    "name": new GameText("Kelp Forest"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                },
                {
                    "id": "SpelunkingCard6",
                    "name": new GameText("Burned Tunnel"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Bone0",
                        "name": "Bone0"
                    },
                    "quantity": 1
                }
            ]
        }),
        new ClassRollDropsBase(1, <ClassRollDropsModel>{
            "chance": 0.25,
            "most": 2,
            "worlds": [
                {
                    "world": "Hyperion Nebula",
                    "monsters": [
                        {
                            "id": "riftAll",
                            "name": new GameText("The Rift"),
                            "area": new GameText("The_Rift"),
                            "hp": 1000,
                            "coins": 6000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 1296.7075357726676
                        },
                        {
                            "id": "mushP",
                            "name": new GameText("Purp Mushroom"),
                            "area": new GameText("Spaceway_Raceway"),
                            "hp": 800000,
                            "coins": 1100,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 232.27881832687504
                        },
                        {
                            "id": "w4a2",
                            "name": new GameText("TV"),
                            "area": new GameText("TV_Outpost"),
                            "hp": 1000000,
                            "coins": 1260,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 330.6789077864464
                        },
                        {
                            "id": "w4a3",
                            "name": new GameText("Donut"),
                            "area": new GameText("Donut_Drive-In"),
                            "hp": 1200000,
                            "coins": 1430,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 311.9592817476724
                        },
                        {
                            "id": "demonP",
                            "name": new GameText("Demon Genie"),
                            "area": new GameText("Outskirts_of_Fallstar_Isle"),
                            "hp": 1600000,
                            "coins": 1660,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 162.96476212990189
                        },
                        {
                            "id": "w4b2",
                            "name": new GameText("Soda Can"),
                            "area": new GameText("Mountainous_Deugh"),
                            "hp": 2100000,
                            "coins": 1850,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 40
                        },
                        {
                            "id": "w4b1",
                            "name": new GameText("Flying Worm"),
                            "area": new GameText("Wurm_Highway"),
                            "hp": 2500000,
                            "coins": 2100,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 523.6852829542366
                        },
                        {
                            "id": "w4b3",
                            "name": new GameText("Gelatinous Cuboid"),
                            "area": new GameText("Jelly_Cube_Bridge"),
                            "hp": 3000000,
                            "coins": 2300,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 268.7407307645938
                        },
                        {
                            "id": "w4b4",
                            "name": new GameText("Choccie"),
                            "area": new GameText("Cocoa_Tunnel"),
                            "hp": 4000000,
                            "coins": 2500,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 80
                        },
                        {
                            "id": "w4b5",
                            "name": new GameText("Biggole Wurm"),
                            "area": new GameText("Standstill_Plains"),
                            "hp": 6000000,
                            "coins": 2700,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 332.41053241276626
                        },
                        {
                            "id": "w4c1",
                            "name": new GameText("Clammie"),
                            "area": new GameText("Shelled_Shores"),
                            "hp": 8000000,
                            "coins": 3100,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 743.530055124129
                        },
                        {
                            "id": "w4c2",
                            "name": new GameText("Octodar"),
                            "area": new GameText("The_Untraveled_Octopath"),
                            "hp": 11000000,
                            "coins": 3500,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 829.3431154065868
                        },
                        {
                            "id": "w4c3",
                            "name": new GameText("Flombeige"),
                            "area": new GameText("Flamboyant_Bayou"),
                            "hp": 15000000,
                            "coins": 4500,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 194.93262340674735
                        },
                        {
                            "id": "w4c4",
                            "name": new GameText("Stilted Seeker"),
                            "area": new GameText("Enclave_of_Eyes"),
                            "hp": 20000000,
                            "coins": 5000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 1143.262629818316
                        }
                    ]
                },
                {
                    "world": "Blunder Hills",
                    "monsters": [
                        {
                            "id": "mushG",
                            "name": new GameText("Green Mushroom"),
                            "area": new GameText("Spore_Meadows"),
                            "hp": 32,
                            "coins": 5,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 2.2811088413887024
                        },
                        {
                            "id": "frogG",
                            "name": new GameText("Frog"),
                            "area": new GameText("Froggy_Fields"),
                            "hp": 120,
                            "coins": 35,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 13.144202578223908
                        },
                        {
                            "id": "beanG",
                            "name": new GameText("Bored Bean"),
                            "area": new GameText("Valley_Of_The_Beans"),
                            "hp": 300,
                            "coins": 70,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 24.52794930585214
                        },
                        {
                            "id": "slimeG",
                            "name": new GameText("Slime"),
                            "area": new GameText("Jungle_Perimeter"),
                            "hp": 500,
                            "coins": 110,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 36.840576746581384
                        },
                        {
                            "id": "snakeG",
                            "name": new GameText("Baby Boa"),
                            "area": new GameText("Winding_Willows"),
                            "hp": 800,
                            "coins": 150,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 48.70293533944303
                        },
                        {
                            "id": "carrotO",
                            "name": new GameText("Carrotman"),
                            "area": new GameText("Vegetable_Patch"),
                            "hp": 1500,
                            "coins": 200,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 63.09573444801933
                        },
                        {
                            "id": "goblinG",
                            "name": new GameText("Glublin"),
                            "area": new GameText("Forest_Outskirts"),
                            "hp": 2500,
                            "coins": 250,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 0.5358867312681466
                        },
                        {
                            "id": "plank",
                            "name": new GameText("Wode Board"),
                            "area": new GameText("Encroaching_Forest_Villas"),
                            "hp": 3500,
                            "coins": 290,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 88.15180350879756
                        },
                        {
                            "id": "frogBIG",
                            "name": new GameText("Gigafrog"),
                            "area": new GameText("Tucked_Away"),
                            "hp": 4500,
                            "coins": 350,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 104.40811230818947
                        },
                        {
                            "id": "branch",
                            "name": new GameText("Walking Stick"),
                            "area": new GameText("The_Base_Of_The_Bark"),
                            "hp": 4500,
                            "coins": 270,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 8.299852399462415
                        },
                        {
                            "id": "acorn",
                            "name": new GameText("Nutto"),
                            "area": new GameText("Hollowed_Trunk"),
                            "hp": 10000,
                            "coins": 300,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 90.88289091276846
                        },
                        {
                            "id": "mushW",
                            "name": new GameText("Wood Mushroom"),
                            "area": new GameText("Where_the_Branches_End"),
                            "hp": 30000,
                            "coins": 440,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 128.28633935556206
                        },
                        {
                            "id": "poopSmall",
                            "name": new GameText("Poop"),
                            "area": new GameText("Ploppy_Sewers"),
                            "hp": 15000,
                            "coins": 480,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 71.8329638300799
                        },
                        {
                            "id": "ratB",
                            "name": new GameText("Rat"),
                            "area": new GameText("Rats_Nest"),
                            "hp": 50000,
                            "coins": 550,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 91.15549419950386
                        },
                        {
                            "id": "poopD",
                            "name": new GameText("Boop"),
                            "area": new GameText("Meel's_Crypt"),
                            "hp": 700000,
                            "coins": 1,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 0.5358867312681466
                        },
                        {
                            "id": "mushR",
                            "name": new GameText("Red Mushroom"),
                            "area": new GameText("Birch_Enclave"),
                            "hp": 1000,
                            "coins": 15,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 6.131336292779301
                        }
                    ]
                },
                {
                    "world": "Yum-Yum Desert",
                    "monsters": [
                        {
                            "id": "jarSand",
                            "name": new GameText("Sandy Pot"),
                            "area": new GameText("Jar_Bridge"),
                            "hp": 5000,
                            "coins": 310,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 93.6048880828484
                        },
                        {
                            "id": "mimicA",
                            "name": new GameText("Mimic"),
                            "area": new GameText("The_Mimic_Hole"),
                            "hp": 9000,
                            "coins": 350,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 104.40811230818947
                        },
                        {
                            "id": "crabcake",
                            "name": new GameText("Crabcake"),
                            "area": new GameText("Dessert_Dunes"),
                            "hp": 13000,
                            "coins": 380,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 112.42897230261576
                        },
                        {
                            "id": "coconut",
                            "name": new GameText("Mafioso"),
                            "area": new GameText("The_Grandioso_Canyon"),
                            "hp": 18000,
                            "coins": 400,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 48.99505578288232
                        },
                        {
                            "id": "sandcastle",
                            "name": new GameText("Sand Castle"),
                            "area": new GameText("Shifty_Sandbox"),
                            "hp": 24000,
                            "coins": 430,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 125.65929358420203
                        },
                        {
                            "id": "pincermin",
                            "name": new GameText("Pincermin"),
                            "area": new GameText("Pincer_Plateau"),
                            "hp": 30000,
                            "coins": 460,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 66.21055276892366
                        },
                        {
                            "id": "potato",
                            "name": new GameText("Mashed Potato"),
                            "area": new GameText("Slamabam_Straightaway"),
                            "hp": 38000,
                            "coins": 490,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 141.3349195158329
                        },
                        {
                            "id": "steak",
                            "name": new GameText("Tyson"),
                            "area": new GameText("The_Ring"),
                            "hp": 47000,
                            "coins": 520,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 149.0994403010139
                        },
                        {
                            "id": "moonman",
                            "name": new GameText("Moonmoon"),
                            "area": new GameText("Up_Up_Down_Down"),
                            "hp": 55000,
                            "coins": 555,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 92.51715892928068
                        },
                        {
                            "id": "sandgiant",
                            "name": new GameText("Sand Giant"),
                            "area": new GameText("Sands_of_Time"),
                            "hp": 70000,
                            "coins": 610,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 107.35678212249628
                        },
                        {
                            "id": "snailZ",
                            "name": new GameText("Snelbie"),
                            "area": new GameText("Djonnuttown"),
                            "hp": 70000,
                            "coins": 670,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 123.2897267809993
                        }
                    ]
                },
                {
                    "world": "Frostbite Tundra",
                    "monsters": [
                        {
                            "id": "sheep",
                            "name": new GameText("Sheepie"),
                            "area": new GameText("Steep_Sheep_Ledge"),
                            "hp": 90000,
                            "coins": 730,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 202.3315357781657
                        },
                        {
                            "id": "flake",
                            "name": new GameText("Frost Flake"),
                            "area": new GameText("Snowfield_Outskirts"),
                            "hp": 110000,
                            "coins": 770,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 3
                        },
                        {
                            "id": "stache",
                            "name": new GameText("Sir Stache"),
                            "area": new GameText("The_Stache_Split"),
                            "hp": 130000,
                            "coins": 800,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 157.07585880121795
                        },
                        {
                            "id": "ram",
                            "name": new GameText("Dedotated Ram"),
                            "area": new GameText("Wam_Wonderland"),
                            "hp": 2000000,
                            "coins": 1500,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 135.4369256423718
                        },
                        {
                            "id": "bloque",
                            "name": new GameText("Bloque"),
                            "area": new GameText("Refrigeration_Station"),
                            "hp": 150000,
                            "coins": 830,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 8.181188424538417
                        },
                        {
                            "id": "mamoth",
                            "name": new GameText("Mamooth"),
                            "area": new GameText("Mamooooth_Mountain"),
                            "hp": 175000,
                            "coins": 865,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 235.71515217694335
                        },
                        {
                            "id": "snowball",
                            "name": new GameText("Snowman"),
                            "area": new GameText("Rollin'_Tundra"),
                            "hp": 200000,
                            "coins": 870,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 17.247390031976664
                        },
                        {
                            "id": "penguin",
                            "name": new GameText("Penguin"),
                            "area": new GameText("Signature_Slopes"),
                            "hp": 230000,
                            "coins": 880,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 177.4595709689546
                        },
                        {
                            "id": "thermostat",
                            "name": new GameText("Thermister"),
                            "area": new GameText("Thermonuclear_Climb"),
                            "hp": 260000,
                            "coins": 920,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 27.867480380008537
                        },
                        {
                            "id": "glass",
                            "name": new GameText("Quenchie"),
                            "area": new GameText("Waterlogged_Entrance"),
                            "hp": 290000,
                            "coins": 955,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 257.6772270961568
                        },
                        {
                            "id": "snakeB",
                            "name": new GameText("Cryosnake"),
                            "area": new GameText("Cryo_Catacombs"),
                            "hp": 330000,
                            "coins": 985,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 203.82762157386847
                        },
                        {
                            "id": "speaker",
                            "name": new GameText("Bop Box"),
                            "area": new GameText("Overpass_of_Sound"),
                            "hp": 400000,
                            "coins": 1020,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 47.92299115228822
                        },
                        {
                            "id": "eye",
                            "name": new GameText("Neyeptune"),
                            "area": new GameText("Crystal_Basecamp"),
                            "hp": 500000,
                            "coins": 1075,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 286.6425255975819
                        },
                        {
                            "id": "skele2",
                            "name": new GameText("Bloodbone"),
                            "area": new GameText("Hell_Hath_Frozen_Over"),
                            "hp": 10000000,
                            "coins": 2500,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 80
                        }
                    ]
                },
                {
                    "world": "Smolderin' Plateau",
                    "monsters": [
                        {
                            "id": "w5a1",
                            "name": new GameText("Suggma"),
                            "area": new GameText("Naut_Sake_Perimeter"),
                            "hp": 25000000,
                            "coins": 6000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 1296.7075357726676
                        },
                        {
                            "id": "w5a2",
                            "name": new GameText("Maccie"),
                            "area": new GameText("Niagrilled_Falls"),
                            "hp": 35000000,
                            "coins": 7000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 433.0808600498888
                        },
                        {
                            "id": "w5a3",
                            "name": new GameText("Mister Brightside"),
                            "area": new GameText("The_Killer_Roundabout"),
                            "hp": 60000000,
                            "coins": 8500,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 1843.1048292398832
                        },
                        {
                            "id": "w5a4",
                            "name": new GameText("Cheese Nub"),
                            "area": new GameText("Cracker_Jack_Lake"),
                            "hp": 90000000,
                            "coins": 10000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 1374.1761236278858
                        },
                        {
                            "id": "w5a5",
                            "name": new GameText("Stiltmole"),
                            "area": new GameText("The_Great_Molehill"),
                            "hp": 130000000,
                            "coins": 12500,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 551.6293005178001
                        },
                        {
                            "id": "w5b1",
                            "name": new GameText("Molti"),
                            "area": new GameText("Erruption_River"),
                            "hp": 200000000,
                            "coins": 15000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 3026.9993006007576
                        },
                        {
                            "id": "w5b2",
                            "name": new GameText("Purgatory Stalker"),
                            "area": new GameText("Mount_Doomish"),
                            "hp": 300000000,
                            "coins": 17000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 3439.35522508325
                        },
                        {
                            "id": "w5b3",
                            "name": new GameText("Citringe"),
                            "area": new GameText("OJ_Bay"),
                            "hp": 420000000,
                            "coins": 19000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 1447.8350210314322
                        },
                        {
                            "id": "w5b4",
                            "name": new GameText("Lampar"),
                            "area": new GameText("Lampar_Lake"),
                            "hp": 600000000,
                            "coins": 22000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 2912.8061453169994
                        },
                        {
                            "id": "w5b5",
                            "name": new GameText("Fire Spirit"),
                            "area": new GameText("Spitfire_River"),
                            "hp": 720000000,
                            "coins": 25000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 1211.5942130940687
                        },
                        {
                            "id": "w5b6",
                            "name": new GameText("Biggole Mole"),
                            "area": new GameText("Miner_Mole_Outskirts"),
                            "hp": 900000000,
                            "coins": 29000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 5562.00278530507
                        },
                        {
                            "id": "w5c1",
                            "name": new GameText("Crawler"),
                            "area": new GameText("Crawly_Catacombs"),
                            "hp": 1200000000,
                            "coins": 36000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 2757.7267762510037
                        },
                        {
                            "id": "w5c2",
                            "name": new GameText("Tremor Wurm"),
                            "area": new GameText("The_Worm_Nest"),
                            "hp": 1500000000,
                            "coins": 50000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 6213.945037258322
                        }
                    ]
                },
                {
                    "world": "Spirited Valley",
                    "monsters": [
                        {
                            "id": "w6a1",
                            "name": new GameText("Sprout Spirit"),
                            "area": new GameText("Gooble_Goop_Creek"),
                            "hp": 3000000000,
                            "coins": 65000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 4849.072698272709
                        },
                        {
                            "id": "w6a2",
                            "name": new GameText("Ricecake"),
                            "area": new GameText("Picnic_Bridgeways"),
                            "hp": 4500000000,
                            "coins": 72000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 12608.756295870424
                        },
                        {
                            "id": "w6a3",
                            "name": new GameText("River Spirit"),
                            "area": new GameText("Irrigation_Station"),
                            "hp": 7000000000,
                            "coins": 80000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 3709.5498270756793
                        },
                        {
                            "id": "w6a4",
                            "name": new GameText("Baby Troll"),
                            "area": new GameText("Troll_Playground"),
                            "hp": 20000000000,
                            "coins": 89000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 2067.618262052764
                        },
                        {
                            "id": "w6a5",
                            "name": new GameText("Woodlin Spirit"),
                            "area": new GameText("Edge_of_the_Valley"),
                            "hp": 42000000000,
                            "coins": 98500,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 16679.241053921276
                        },
                        {
                            "id": "w6b1",
                            "name": new GameText("Bamboo Spirit"),
                            "area": new GameText("Bamboo_Laboredge"),
                            "hp": 130000000000,
                            "coins": 130000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 21459.619685071917
                        },
                        {
                            "id": "w6b2",
                            "name": new GameText("Lantern Spirit"),
                            "area": new GameText("Lightway_Path"),
                            "hp": 250000000000,
                            "coins": 145000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 16355.443144495368
                        },
                        {
                            "id": "w6b3",
                            "name": new GameText("Mama Troll"),
                            "area": new GameText("Troll_Broodnest"),
                            "hp": 370000000000,
                            "coins": 160000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 11165.060235267156
                        },
                        {
                            "id": "w6b4",
                            "name": new GameText("Leek Spirit"),
                            "area": new GameText("Above_the_Clouds"),
                            "hp": 610000000000,
                            "coins": 175000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 28041.887827458857
                        },
                        {
                            "id": "w6c1",
                            "name": new GameText("Ceramic Spirit"),
                            "area": new GameText("Sleepy_Skyline"),
                            "hp": 1250000000000,
                            "coins": 200000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 31587.3410737698
                        },
                        {
                            "id": "w6c2",
                            "name": new GameText("Skydoggie Spirit"),
                            "area": new GameText("Dozey_Dogpark"),
                            "hp": 1600000000000,
                            "coins": 230000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 24819.082808082945
                        },
                        {
                            "id": "w6d1",
                            "name": new GameText("Royal Egg"),
                            "area": new GameText("Yolkrock_Basin"),
                            "hp": 3000000000000,
                            "coins": 350000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 22777.505001145804
                        },
                        {
                            "id": "w6d2",
                            "name": new GameText("Minichief Spirit"),
                            "area": new GameText("Chieftain_Stairway"),
                            "hp": 5500000000000,
                            "coins": 400000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 15595.675062937851
                        },
                        {
                            "id": "w6d3",
                            "name": new GameText("Samurai Guardian"),
                            "area": new GameText("Emperor's_Castle_Doorstep"),
                            "hp": 10000000000000,
                            "coins": 500000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 9403.700588870015
                        }
                    ]
                },
                {
                    "world": "Shimmerfin Deep",
                    "monsters": [
                        {
                            "id": "w7a1",
                            "name": new GameText("Equinox Broadbass"),
                            "area": new GameText("Refraction_Bend"),
                            "hp": 70000000000000,
                            "coins": 1100000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 146664.97770140483
                        },
                        {
                            "id": "w7a2",
                            "name": new GameText("Doodlefish"),
                            "area": new GameText("Doodle_Reef"),
                            "hp": 1000000000000000,
                            "coins": 1600000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 24980.156258422423
                        },
                        {
                            "id": "w7a3",
                            "name": new GameText("Eamsy Earl"),
                            "area": new GameText("Seaweed_Street"),
                            "hp": 25000000000000000,
                            "coins": 2500000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 134475.43946759828
                        },
                        {
                            "id": "w7a4",
                            "name": new GameText("Shellslug"),
                            "area": new GameText("Barnacle_Curb"),
                            "hp": 1000000000000000000,
                            "coins": 3500000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 47971.192928004755
                        },
                        {
                            "id": "w7a5",
                            "name": new GameText("Balloonfish"),
                            "area": new GameText("Balloon_Bay"),
                            "hp": 25000000000000000000,
                            "coins": 4700000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 61306.828097122496
                        },
                        {
                            "id": "w7a6",
                            "name": new GameText("Noble Clam"),
                            "area": new GameText("The_Clamworks"),
                            "hp": 1000000000000000000,
                            "coins": 7000000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 85379.06967292346
                        },
                        {
                            "id": "w7a7",
                            "name": new GameText("Litterfish"),
                            "area": new GameText("Plastic_Basin"),
                            "hp": 3000000000000000000000,
                            "coins": 10000000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 1069210.6384139701
                        },
                        {
                            "id": "w7a8",
                            "name": new GameText("Pufferblob"),
                            "area": new GameText("Puffpuff_Overpass"),
                            "hp": 20000000000000000000000,
                            "coins": 13000000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 939974.0495443168
                        },
                        {
                            "id": "w7a10",
                            "name": new GameText("Spearfish"),
                            "area": new GameText("Middle_of_Nowhere"),
                            "hp": 99999999999999991611392,
                            "coins": 25300000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 580314.6559058707
                        },
                        {
                            "id": "w7a9",
                            "name": new GameText("Demonblub"),
                            "area": new GameText("Pinpoint_Summit"),
                            "hp": 499999999999999991611392,
                            "coins": 17000000,
                            "item": {
                                "id": "Tach0",
                                "name": "Tach0"
                            },
                            "quantity": 1723760.9307209786
                        },
                        {
                            "id": "w7a11",
                            "name": new GameText("Coralcave Crab"),
                            "area": new GameText("Coralcave_Outskirts"),
                            "hp": 2999999999999999949668352,
                            "coins": 35000000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 1447296.5776378778
                        },
                        {
                            "id": "w7a12",
                            "name": new GameText("Coralcave Guardian"),
                            "area": new GameText("Coralcave_Perimeter"),
                            "hp": 100000000000000004764729344,
                            "coins": 50000000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 437027.0528612188
                        },
                        {
                            "id": "w7b1",
                            "name": new GameText("Trench Fish"),
                            "area": new GameText("Deep_End_of_the_Koipond"),
                            "hp": 5000000000000000000000,
                            "coins": 12500000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 314194.96907421557
                        },
                        {
                            "id": "w7b2",
                            "name": new GameText("Boomy Mine"),
                            "area": new GameText("Minefield"),
                            "hp": 399999999999999966445568,
                            "coins": 35000000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 1447296.5776378778
                        },
                        {
                            "id": "w7b3",
                            "name": new GameText("Pirate Underling"),
                            "area": new GameText("Pirate_Upper_Deck"),
                            "hp": 20000000000000001811939328,
                            "coins": 50000000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 437027.0528612188
                        },
                        {
                            "id": "w7b4",
                            "name": new GameText("Eggroll"),
                            "area": new GameText("Sushi_Perimeter"),
                            "hp": 400000000000000019058917376,
                            "coins": 70000000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 6161122.580951966
                        },
                        {
                            "id": "w7b5",
                            "name": new GameText("Jellofish"),
                            "area": new GameText("Jellofish_Fields"),
                            "hp": 1000000000000000013287555072,
                            "coins": 150000000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 2730220.569415354
                        },
                        {
                            "id": "w7b6",
                            "name": new GameText("Kelpfish"),
                            "area": new GameText("Where_the_Kelp_Meets_Trench"),
                            "hp": 19999999999999999166239473664,
                            "coins": 250000000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 13450413.29829759
                        },
                        {
                            "id": "w7b7",
                            "name": new GameText("Mantaray"),
                            "area": new GameText("Trench_Precipice"),
                            "hp": 500000000000000009942312419328,
                            "coins": 600000000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 9120055.51013166
                        },
                        {
                            "id": "w7b8",
                            "name": new GameText("Glowfish"),
                            "area": new GameText("The_Glowing_Underbelly"),
                            "hp": 9999999999999999635896294965248,
                            "coins": 2500000000,
                            "item": {
                                "id": "Tach3",
                                "name": "Tach3"
                            },
                            "quantity": 67464075.61846066
                        },
                        {
                            "id": "w7b9",
                            "name": new GameText("Ancientfish"),
                            "area": new GameText("Ancient_Fissure"),
                            "hp": 499999999999999972787615493521408,
                            "coins": 3500000000,
                            "item": {
                                "id": "Tach2",
                                "name": "Tach2"
                            },
                            "quantity": 144627880.403471
                        },
                        {
                            "id": "w7b10",
                            "name": new GameText("Magni Pufferfin"),
                            "area": new GameText("Molten_Edge"),
                            "hp": 1999999999999999891150461974085632,
                            "coins": 5000000000,
                            "item": {
                                "id": "Tach1",
                                "name": "Tach1"
                            },
                            "quantity": 287174575.8780938
                        },
                        {
                            "id": "w7b11",
                            "name": new GameText("Pirate Deckhand"),
                            "area": new GameText("Pirate_Mess_Hall"),
                            "hp": 4999999999999999817948147482624,
                            "coins": 500000000,
                            "item": {
                                "id": "Tach5",
                                "name": "Tach5"
                            },
                            "quantity": 2955106.966666045
                        },
                        {
                            "id": "w7b12",
                            "name": new GameText("Dreadnaught Captain"),
                            "area": new GameText("Dreadnaught_Chamber"),
                            "hp": 749999999999999959181423240282112,
                            "coins": 2000000000,
                            "item": {
                                "id": "Tach4",
                                "name": "Tach4"
                            },
                            "quantity": 25995833.87150724
                        }
                    ]
                }
            ],
            "unplaced": [
                {
                    "id": "ForgeA",
                    "name": new GameText("Fire Forge"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "ForgeB",
                    "name": new GameText("Cinder Forge"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "Bandit_Bob",
                    "name": new GameText("Bandit Bob"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "SoulCard1",
                    "name": new GameText("Forest Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard2",
                    "name": new GameText("Dune Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard3",
                    "name": new GameText("Rooted Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard4",
                    "name": new GameText("Frigid Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard5",
                    "name": new GameText("Squishy Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard6",
                    "name": new GameText("Oozie Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard7",
                    "name": new GameText("Breezy Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SoulCard8",
                    "name": new GameText("Deepsea Soul"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard1",
                    "name": new GameText("Froge"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard2",
                    "name": new GameText("Crabbo"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard3",
                    "name": new GameText("Scorpie"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard4",
                    "name": new GameText("Mousey"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard5",
                    "name": new GameText("Owlio"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard6",
                    "name": new GameText("Pingy"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard7",
                    "name": new GameText("Bunny"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard8",
                    "name": new GameText("Dung Beat"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard9",
                    "name": new GameText("Honker"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard10",
                    "name": new GameText("Blobfish"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "CritterCard11",
                    "name": new GameText("Tuttle"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "rift1",
                    "name": new GameText("Rift Spooker"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Tach1",
                        "name": "Tach1"
                    },
                    "quantity": 1296.7075357726676
                },
                {
                    "id": "rift2",
                    "name": new GameText("Rift Slug"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Tach1",
                        "name": "Tach1"
                    },
                    "quantity": 1296.7075357726676
                },
                {
                    "id": "rift3",
                    "name": new GameText("Rift Jocund"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Tach1",
                        "name": "Tach1"
                    },
                    "quantity": 1296.7075357726676
                },
                {
                    "id": "rift4",
                    "name": new GameText("Rift Hivemind"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Tach1",
                        "name": "Tach1"
                    },
                    "quantity": 1296.7075357726676
                },
                {
                    "id": "rift5",
                    "name": new GameText("Rift Stalker"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 6000,
                    "item": {
                        "id": "Tach1",
                        "name": "Tach1"
                    },
                    "quantity": 1296.7075357726676
                },
                {
                    "id": "frogP",
                    "name": new GameText("Poisonic Frog"),
                    "area": undefined,
                    "hp": 50,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "frogNest",
                    "name": new GameText("Frog Nest"),
                    "area": undefined,
                    "hp": 3000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "frogD",
                    "name": new GameText("Globohopper"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "frogY",
                    "name": new GameText("King Frog"),
                    "area": undefined,
                    "hp": 2500,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "frogR",
                    "name": new GameText("Lava Slimer"),
                    "area": undefined,
                    "hp": 2500,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "frogW",
                    "name": new GameText("Chromatium Frog"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "frogGG",
                    "name": new GameText("Eldritch Croaker"),
                    "area": undefined,
                    "hp": 20000,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "frogGR",
                    "name": new GameText("Grandfrogger"),
                    "area": undefined,
                    "hp": 700,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "frogGR2",
                    "name": new GameText("Rotting Grandfrogger"),
                    "area": undefined,
                    "hp": 17500,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "frogGR3",
                    "name": new GameText("Forlorn Grandfrogger"),
                    "area": undefined,
                    "hp": 350000,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "frogGR4",
                    "name": new GameText("Vengeful Grandfrogger"),
                    "area": undefined,
                    "hp": 1400000,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "Meteor",
                    "name": new GameText("Fallen Meteor"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "rocky",
                    "name": new GameText("Grumblo"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "cactus",
                    "name": new GameText("Cactopunk"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "totem",
                    "name": new GameText("Lazlo"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "target",
                    "name": new GameText("Target"),
                    "area": undefined,
                    "hp": 18500,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "steakR",
                    "name": new GameText("Beefie"),
                    "area": undefined,
                    "hp": 23000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "potatoB",
                    "name": new GameText("Crescent Spud"),
                    "area": undefined,
                    "hp": 18500,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "snakeZ",
                    "name": new GameText("Snakenhotep"),
                    "area": undefined,
                    "hp": 1750,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "snakeZ2",
                    "name": new GameText("Enraged Snakenhotep"),
                    "area": undefined,
                    "hp": 12250,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "snakeZ3",
                    "name": new GameText("Inevitable Snakenhotep"),
                    "area": undefined,
                    "hp": 1750000,
                    "coins": 25000,
                    "item": {
                        "id": "Tach4",
                        "name": "Tach4"
                    },
                    "quantity": 1211.5942130940687
                },
                {
                    "id": "iceknight",
                    "name": new GameText("Ice Guard"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "iceBossZ",
                    "name": new GameText("Glaciaxus"),
                    "area": undefined,
                    "hp": 2800,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "iceBossZ2",
                    "name": new GameText("Golden Glaciaxus"),
                    "area": undefined,
                    "hp": 66000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "iceBossZ3",
                    "name": new GameText("Caustic Glaciaxus"),
                    "area": undefined,
                    "hp": 4480000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "rockG",
                    "name": new GameText("Healing Rune"),
                    "area": undefined,
                    "hp": 1600,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "rockB",
                    "name": new GameText("Shielding Rune"),
                    "area": undefined,
                    "hp": 2500,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "rockS",
                    "name": new GameText("Skeleton Rune"),
                    "area": undefined,
                    "hp": 20000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Iceball",
                    "name": new GameText("Ice Ball"),
                    "area": undefined,
                    "hp": 200000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "caveA",
                    "name": new GameText("Demon Hound"),
                    "area": undefined,
                    "hp": 25000000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "caveB",
                    "name": new GameText("Gloomie Mushroom"),
                    "area": undefined,
                    "hp": 2500000000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "caveC",
                    "name": new GameText("Ancient Golem"),
                    "area": undefined,
                    "hp": 30000000000000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "caveD",
                    "name": new GameText("Crystal Glunko"),
                    "area": undefined,
                    "hp": 10000000000000000000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "reindeer",
                    "name": new GameText("Spirit Reindeer"),
                    "area": undefined,
                    "hp": 500000000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "w7c3",
                    "name": new GameText("Guppy"),
                    "area": undefined,
                    "hp": 2000000000000000084841274748035923968,
                    "coins": 5000000000,
                    "item": {
                        "id": "Tach1",
                        "name": "Tach1"
                    },
                    "quantity": 287174575.8780938
                },
                {
                    "id": "w7d1",
                    "name": new GameText("RIP Tide"),
                    "area": undefined,
                    "hp": 10000000000000,
                    "coins": 65000,
                    "item": {
                        "id": "Tach3",
                        "name": "Tach3"
                    },
                    "quantity": 4849.072698272709
                },
                {
                    "id": "shovelR",
                    "name": new GameText("Dig Doug"),
                    "area": undefined,
                    "hp": 14000,
                    "coins": 220,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 68.74694706360835
                },
                {
                    "id": "skele",
                    "name": new GameText("Xylobone"),
                    "area": undefined,
                    "hp": 200000,
                    "coins": 100,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 33.81216689031207
                },
                {
                    "id": "poopBig",
                    "name": new GameText("Dr Defecaus"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "slimeB",
                    "name": new GameText("Glunko The Massive"),
                    "area": undefined,
                    "hp": 10000,
                    "coins": 500,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 143.9282377032906
                },
                {
                    "id": "xmasEvent",
                    "name": new GameText("Giftmas Blobulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 10,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 4.256699612603923
                },
                {
                    "id": "xmasEvent2",
                    "name": new GameText("Meaning of Giftmas"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 10,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 4.256699612603923
                },
                {
                    "id": "xmasEvent3",
                    "name": new GameText("Golden Giftmas Box"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 10,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 4.256699612603923
                },
                {
                    "id": "xmasEvent4",
                    "name": new GameText("Big Ol Giftmas Box"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "loveEvent",
                    "name": new GameText("Loveulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "loveEvent2",
                    "name": new GameText("Chocco Box"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "loveEvent3",
                    "name": new GameText("Giant Rose"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "EasterEvent1",
                    "name": new GameText("Egggulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "EasterEvent2",
                    "name": new GameText("Egg Capsule"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "SummerEvent1",
                    "name": new GameText("Coastiolyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "SummerEvent2",
                    "name": new GameText("Summer Spirit"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "springEvent1",
                    "name": new GameText("Bubbulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "springEvent2",
                    "name": new GameText("Spring Splendor"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "fallEvent1",
                    "name": new GameText("Halloween Pumpkin"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "anni4Event1",
                    "name": new GameText("IdleOn 4th Anniversary"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "cropfallEvent1",
                    "name": new GameText("Bort The Cornhusk"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "luckEvent1",
                    "name": new GameText("Luckulyte"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "luckEvent2",
                    "name": new GameText("Potluck"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "anni5Event1",
                    "name": new GameText("IdleOn 5th Anniversary"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "fallEvent2",
                    "name": new GameText("Halloween Grave"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "xmasEvent5",
                    "name": new GameText("Giftmas Snowman Friend"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "ghost",
                    "name": new GameText("Ghost"),
                    "area": undefined,
                    "hp": 1000,
                    "coins": 10,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 4.256699612603923
                },
                {
                    "id": "slimeR",
                    "name": new GameText("Valenslime"),
                    "area": undefined,
                    "hp": 500,
                    "coins": 10,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 4.256699612603923
                },
                {
                    "id": "sheepB",
                    "name": new GameText("Floofie"),
                    "area": undefined,
                    "hp": 300,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "snakeY",
                    "name": new GameText("Shell Snake"),
                    "area": undefined,
                    "hp": 170,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "crabcakeB",
                    "name": new GameText("Mr Blueberry"),
                    "area": undefined,
                    "hp": 500,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "shovelY",
                    "name": new GameText("Plasti Doug"),
                    "area": undefined,
                    "hp": 14000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "fm_rat",
                    "name": new GameText("Verminous"),
                    "area": undefined,
                    "hp": 100000,
                    "coins": 69,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 24.21236351211229
                },
                {
                    "id": "Fish1",
                    "name": new GameText("Goldfish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish2",
                    "name": new GameText("Hermit Can"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish3",
                    "name": new GameText("Jellyfish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish4",
                    "name": new GameText("Bloach"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish5",
                    "name": new GameText("Skelefish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish6",
                    "name": new GameText("Shark"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish7",
                    "name": new GameText("Manta Ray"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish8",
                    "name": new GameText("Kraken"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish9",
                    "name": new GameText("Icefish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish10",
                    "name": new GameText("Shellfish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish11",
                    "name": new GameText("Jumbo Shrimp"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish12",
                    "name": new GameText("Caulifish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish13",
                    "name": new GameText("Equinox Fish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "Fish14",
                    "name": new GameText("Trench Fish"),
                    "area": undefined,
                    "hp": 750000,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest1",
                    "name": new GameText("Fly Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest2",
                    "name": new GameText("Butterfly Bar"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest3",
                    "name": new GameText("Sentient Bowl"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest4",
                    "name": new GameText("Grocery Bag"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest5",
                    "name": new GameText("Snowden"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest6",
                    "name": new GameText("Icicle Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest7",
                    "name": new GameText("Bee Hive"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest8",
                    "name": new GameText("Fairy Hovel"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest9",
                    "name": new GameText("Scarab Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest10",
                    "name": new GameText("Mote Hovel"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest11",
                    "name": new GameText("Equinox Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest12",
                    "name": new GameText("Ladybug Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest13",
                    "name": new GameText("Firefly Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest14",
                    "name": new GameText("Fractal Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BugNest15",
                    "name": new GameText("Litter Nest"),
                    "area": undefined,
                    "hp": 999999999,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "BossPart",
                    "name": new GameText("Error"),
                    "area": undefined,
                    "hp": 69420,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "EfauntArm",
                    "name": new GameText("Error"),
                    "area": undefined,
                    "hp": 69420,
                    "coins": 1,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard0",
                    "name": new GameText("Fearful Tunnel"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard1",
                    "name": new GameText("Decaying Crevasse"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard2",
                    "name": new GameText("Buried Church"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard3",
                    "name": new GameText("One Way Opening"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard4",
                    "name": new GameText("Plunder Cranny"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard5",
                    "name": new GameText("Kelp Forest"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                },
                {
                    "id": "SpelunkingCard6",
                    "name": new GameText("Burned Tunnel"),
                    "area": undefined,
                    "hp": 420,
                    "coins": 0,
                    "item": {
                        "id": "Tach0",
                        "name": "Tach0"
                    },
                    "quantity": 0.5358867312681466
                }
            ]
        })    
]
}
