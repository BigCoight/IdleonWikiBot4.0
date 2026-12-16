import { CelestialSkullTaskRepoRowModel } from '../model/celestialSkullTaskRepoRowModel';
import { GameText } from '../model/gameText';

export class CelestialSkullTaskRepoRowBase { constructor(public index: number, public data: CelestialSkullTaskRepoRowModel) { } }



export const initCelestialSkullTaskRepo = () => {
    return [    
        new CelestialSkullTaskRepoRowBase(0, <CelestialSkullTaskRepoRowModel>{
            "number": 1,
            "claimed": 0,
            "monster": "mushG",
            "name": new GameText("Green Mushroom"),
            "kills": 1000000000000,
            "crystalSkulls": 1,
            "dropOdds": 10000
        }),
        new CelestialSkullTaskRepoRowBase(1, <CelestialSkullTaskRepoRowModel>{
            "number": 2,
            "claimed": 1,
            "monster": "mushR",
            "name": new GameText("Red Mushroom"),
            "kills": 1200000000000,
            "crystalSkulls": 2,
            "dropOdds": 17250
        }),
        new CelestialSkullTaskRepoRowBase(2, <CelestialSkullTaskRepoRowModel>{
            "number": 3,
            "claimed": 2,
            "monster": "frogG",
            "name": new GameText("Frog"),
            "kills": 1440000000000,
            "crystalSkulls": 3,
            "dropOdds": 26449.999999999996
        }),
        new CelestialSkullTaskRepoRowBase(3, <CelestialSkullTaskRepoRowModel>{
            "number": 4,
            "claimed": 3,
            "monster": "beanG",
            "name": new GameText("Bored Bean"),
            "kills": 1727999999999.9998,
            "crystalSkulls": 4,
            "dropOdds": 38021.87499999999
        }),
        new CelestialSkullTaskRepoRowBase(4, <CelestialSkullTaskRepoRowModel>{
            "number": 5,
            "claimed": 4,
            "monster": "slimeG",
            "name": new GameText("Slime"),
            "kills": 2073600000000,
            "crystalSkulls": 5,
            "dropOdds": 52470.187499999985
        }),
        new CelestialSkullTaskRepoRowBase(5, <CelestialSkullTaskRepoRowModel>{
            "number": 6,
            "claimed": 5,
            "monster": "snakeG",
            "name": new GameText("Baby Boa"),
            "kills": 2488319999999.9995,
            "crystalSkulls": 6,
            "dropOdds": 70397.50156249998
        }),
        new CelestialSkullTaskRepoRowBase(6, <CelestialSkullTaskRepoRowModel>{
            "number": 7,
            "claimed": 6,
            "monster": "carrotO",
            "name": new GameText("Carrotman"),
            "kills": 2985983999999.9995,
            "crystalSkulls": 7,
            "dropOdds": 92522.43062499996
        }),
        new CelestialSkullTaskRepoRowBase(7, <CelestialSkullTaskRepoRowModel>{
            "number": 8,
            "claimed": 7,
            "monster": "goblinG",
            "name": new GameText("Glublin"),
            "kills": 3583180799999.999,
            "crystalSkulls": 8,
            "dropOdds": 106400.79521874995
        }),
        new CelestialSkullTaskRepoRowBase(8, <CelestialSkullTaskRepoRowModel>{
            "number": 9,
            "claimed": 8,
            "monster": "plank",
            "name": new GameText("Wode Board"),
            "kills": 4299816959999.9985,
            "crystalSkulls": 9,
            "dropOdds": 122360.91450156242
        }),
        new CelestialSkullTaskRepoRowBase(9, <CelestialSkullTaskRepoRowModel>{
            "number": 10,
            "claimed": 9,
            "monster": "frogBIG",
            "name": new GameText("Gigafrog"),
            "kills": 5159780351999.998,
            "crystalSkulls": 10,
            "dropOdds": 140715.05167679678
        }),
        new CelestialSkullTaskRepoRowBase(10, <CelestialSkullTaskRepoRowModel>{
            "number": 11,
            "claimed": 10,
            "monster": "poopSmall",
            "name": new GameText("Poop"),
            "kills": 6191736422399.997,
            "crystalSkulls": 13,
            "dropOdds": 161822.30942831628
        }),
        new CelestialSkullTaskRepoRowBase(11, <CelestialSkullTaskRepoRowModel>{
            "number": 12,
            "claimed": 11,
            "monster": "ratB",
            "name": new GameText("Rat"),
            "kills": 7430083706879.997,
            "crystalSkulls": 14,
            "dropOdds": 186095.6558425637
        }),
        new CelestialSkullTaskRepoRowBase(12, <CelestialSkullTaskRepoRowModel>{
            "number": 13,
            "claimed": 12,
            "monster": "branch",
            "name": new GameText("Walking Stick"),
            "kills": 8916100448255.996,
            "crystalSkulls": 15,
            "dropOdds": 214010.00421894825
        }),
        new CelestialSkullTaskRepoRowBase(13, <CelestialSkullTaskRepoRowModel>{
            "number": 14,
            "claimed": 13,
            "monster": "acorn",
            "name": new GameText("Nutto"),
            "kills": 10699320537907.195,
            "crystalSkulls": 16,
            "dropOdds": 246111.50485179047
        }),
        new CelestialSkullTaskRepoRowBase(14, <CelestialSkullTaskRepoRowModel>{
            "number": 15,
            "claimed": 14,
            "monster": "mushW",
            "name": new GameText("Wood Mushroom"),
            "kills": 12839184645488.633,
            "crystalSkulls": 17,
            "dropOdds": 283028.230579559
        }),
        new CelestialSkullTaskRepoRowBase(15, <CelestialSkullTaskRepoRowModel>{
            "number": 16,
            "claimed": 15,
            "monster": "jarSand",
            "name": new GameText("Sandy Pot"),
            "kills": 15407021574586.36,
            "crystalSkulls": 18,
            "dropOdds": 325482.46516649285
        }),
        new CelestialSkullTaskRepoRowBase(16, <CelestialSkullTaskRepoRowModel>{
            "number": 17,
            "claimed": 16,
            "monster": "mimicA",
            "name": new GameText("Mimic"),
            "kills": 18488425889503.633,
            "crystalSkulls": 19,
            "dropOdds": 374304.8349414667
        }),
        new CelestialSkullTaskRepoRowBase(17, <CelestialSkullTaskRepoRowModel>{
            "number": 18,
            "claimed": 17,
            "monster": "crabcake",
            "name": new GameText("Crabcake"),
            "kills": 22186111067404.355,
            "crystalSkulls": 20,
            "dropOdds": 430450.5601826867
        }),
        new CelestialSkullTaskRepoRowBase(18, <CelestialSkullTaskRepoRowModel>{
            "number": 19,
            "claimed": 18,
            "monster": "coconut",
            "name": new GameText("Mafioso"),
            "kills": 26623333280885.227,
            "crystalSkulls": 21,
            "dropOdds": 495018.14421008964
        }),
        new CelestialSkullTaskRepoRowBase(19, <CelestialSkullTaskRepoRowModel>{
            "number": 20,
            "claimed": 19,
            "monster": "sandcastle",
            "name": new GameText("Sand Castle"),
            "kills": 31947999937062.27,
            "crystalSkulls": 22,
            "dropOdds": 569270.865841603
        }),
        new CelestialSkullTaskRepoRowBase(20, <CelestialSkullTaskRepoRowModel>{
            "number": 21,
            "claimed": 20,
            "monster": "pincermin",
            "name": new GameText("Pincermin"),
            "kills": 38337599924474.73,
            "crystalSkulls": 25,
            "dropOdds": 654661.4957178435
        }),
        new CelestialSkullTaskRepoRowBase(21, <CelestialSkullTaskRepoRowModel>{
            "number": 22,
            "claimed": 21,
            "monster": "potato",
            "name": new GameText("Mashed Potato"),
            "kills": 46005119909369.67,
            "crystalSkulls": 26,
            "dropOdds": 752860.72007552
        }),
        new CelestialSkullTaskRepoRowBase(22, <CelestialSkullTaskRepoRowModel>{
            "number": 23,
            "claimed": 22,
            "monster": "steak",
            "name": new GameText("Tyson"),
            "kills": 55206143891243.6,
            "crystalSkulls": 27,
            "dropOdds": 865789.8280868479
        }),
        new CelestialSkullTaskRepoRowBase(23, <CelestialSkullTaskRepoRowModel>{
            "number": 24,
            "claimed": 23,
            "monster": "moonman",
            "name": new GameText("Moonmoon"),
            "kills": 66247372669492.305,
            "crystalSkulls": 28,
            "dropOdds": 995658.302299875
        }),
        new CelestialSkullTaskRepoRowBase(24, <CelestialSkullTaskRepoRowModel>{
            "number": 25,
            "claimed": 24,
            "monster": "sandgiant",
            "name": new GameText("Sand Giant"),
            "kills": 79496847203390.77,
            "crystalSkulls": 29,
            "dropOdds": 1145007.0476448562
        }),
        new CelestialSkullTaskRepoRowBase(25, <CelestialSkullTaskRepoRowModel>{
            "number": 26,
            "claimed": 25,
            "monster": "snailZ",
            "name": new GameText("Snelbie"),
            "kills": 95396216644068.92,
            "crystalSkulls": 30,
            "dropOdds": 1316758.1047915847
        }),
        new CelestialSkullTaskRepoRowBase(26, <CelestialSkullTaskRepoRowModel>{
            "number": 27,
            "claimed": 26,
            "monster": "sheep",
            "name": new GameText("Sheepie"),
            "kills": 114475459972882.7,
            "crystalSkulls": 31,
            "dropOdds": 1514271.8205103222
        }),
        new CelestialSkullTaskRepoRowBase(27, <CelestialSkullTaskRepoRowModel>{
            "number": 28,
            "claimed": 27,
            "monster": "flake",
            "name": new GameText("Frost Flake"),
            "kills": 137370551967459.25,
            "crystalSkulls": 32,
            "dropOdds": 1741412.5935868702
        }),
        new CelestialSkullTaskRepoRowBase(28, <CelestialSkullTaskRepoRowModel>{
            "number": 29,
            "claimed": 28,
            "monster": "stache",
            "name": new GameText("Sir Stache"),
            "kills": 164844662360951.06,
            "crystalSkulls": 33,
            "dropOdds": 2002624.4826249008
        }),
        new CelestialSkullTaskRepoRowBase(29, <CelestialSkullTaskRepoRowModel>{
            "number": 30,
            "claimed": 29,
            "monster": "bloque",
            "name": new GameText("Bloque"),
            "kills": 197813594833141.28,
            "crystalSkulls": 34,
            "dropOdds": 2303018.1550186356
        }),
        new CelestialSkullTaskRepoRowBase(30, <CelestialSkullTaskRepoRowModel>{
            "number": 31,
            "claimed": 30,
            "monster": "mamoth",
            "name": new GameText("Mamooth"),
            "kills": 237376313799769.56,
            "crystalSkulls": 37,
            "dropOdds": 2648470.8782714307
        }),
        new CelestialSkullTaskRepoRowBase(31, <CelestialSkullTaskRepoRowModel>{
            "number": 32,
            "claimed": 31,
            "monster": "snowball",
            "name": new GameText("Snowman"),
            "kills": 284851576559723.5,
            "crystalSkulls": 38,
            "dropOdds": 3045741.5100121447
        }),
        new CelestialSkullTaskRepoRowBase(32, <CelestialSkullTaskRepoRowModel>{
            "number": 33,
            "claimed": 32,
            "monster": "penguin",
            "name": new GameText("Penguin"),
            "kills": 341821891871668.1,
            "crystalSkulls": 39,
            "dropOdds": 3502602.736513966
        }),
        new CelestialSkullTaskRepoRowBase(33, <CelestialSkullTaskRepoRowModel>{
            "number": 34,
            "claimed": 33,
            "monster": "thermostat",
            "name": new GameText("Thermister"),
            "kills": 410186270246001.7,
            "crystalSkulls": 40,
            "dropOdds": 4027993.146991061
        }),
        new CelestialSkullTaskRepoRowBase(34, <CelestialSkullTaskRepoRowModel>{
            "number": 35,
            "claimed": 34,
            "monster": "glass",
            "name": new GameText("Quenchie"),
            "kills": 492223524295202,
            "crystalSkulls": 41,
            "dropOdds": 4632192.11903972
        }),
        new CelestialSkullTaskRepoRowBase(35, <CelestialSkullTaskRepoRowModel>{
            "number": 36,
            "claimed": 35,
            "monster": "snakeB",
            "name": new GameText("Cryosnake"),
            "kills": 590668229154242.5,
            "crystalSkulls": 42,
            "dropOdds": 5327020.936895677
        }),
        new CelestialSkullTaskRepoRowBase(36, <CelestialSkullTaskRepoRowModel>{
            "number": 37,
            "claimed": 36,
            "monster": "speaker",
            "name": new GameText("Bop Box"),
            "kills": 708801874985090.9,
            "crystalSkulls": 43,
            "dropOdds": 6126074.077430029
        }),
        new CelestialSkullTaskRepoRowBase(37, <CelestialSkullTaskRepoRowModel>{
            "number": 38,
            "claimed": 37,
            "monster": "eye",
            "name": new GameText("Neyeptune"),
            "kills": 850562249982109,
            "crystalSkulls": 44,
            "dropOdds": 7044985.189044532
        }),
        new CelestialSkullTaskRepoRowBase(38, <CelestialSkullTaskRepoRowModel>{
            "number": 39,
            "claimed": 38,
            "monster": "ram",
            "name": new GameText("Dedotated Ram"),
            "kills": 1020674699978530.9,
            "crystalSkulls": 45,
            "dropOdds": 8101732.967401211
        }),
        new CelestialSkullTaskRepoRowBase(39, <CelestialSkullTaskRepoRowModel>{
            "number": 40,
            "claimed": 39,
            "monster": "skele2",
            "name": new GameText("Bloodbone"),
            "kills": 1224809639974237,
            "crystalSkulls": 46,
            "dropOdds": 9316992.912511392
        }),
        new CelestialSkullTaskRepoRowBase(40, <CelestialSkullTaskRepoRowModel>{
            "number": 41,
            "claimed": 40,
            "monster": "mushP",
            "name": new GameText("Purp Mushroom"),
            "kills": 1469771567969084.2,
            "crystalSkulls": 49,
            "dropOdds": 10714541.849388102
        }),
        new CelestialSkullTaskRepoRowBase(41, <CelestialSkullTaskRepoRowModel>{
            "number": 42,
            "claimed": 41,
            "monster": "w4a2",
            "name": new GameText("TV"),
            "kills": 1763725881562901,
            "crystalSkulls": 50,
            "dropOdds": 12321723.126796314
        }),
        new CelestialSkullTaskRepoRowBase(42, <CelestialSkullTaskRepoRowModel>{
            "number": 43,
            "claimed": 42,
            "monster": "w4a3",
            "name": new GameText("Donut"),
            "kills": 2116471057875481.2,
            "crystalSkulls": 51,
            "dropOdds": 14169981.595815761
        }),
        new CelestialSkullTaskRepoRowBase(43, <CelestialSkullTaskRepoRowModel>{
            "number": 44,
            "claimed": 43,
            "monster": "demonP",
            "name": new GameText("Demon Genie"),
            "kills": 2539765269450577.5,
            "crystalSkulls": 52,
            "dropOdds": 16295478.835188124
        }),
        new CelestialSkullTaskRepoRowBase(44, <CelestialSkullTaskRepoRowModel>{
            "number": 45,
            "claimed": 44,
            "monster": "w4b2",
            "name": new GameText("Soda Can"),
            "kills": 3047718323340692.5,
            "crystalSkulls": 53,
            "dropOdds": 18739800.660466343
        }),
        new CelestialSkullTaskRepoRowBase(45, <CelestialSkullTaskRepoRowModel>{
            "number": 46,
            "claimed": 45,
            "monster": "w4b1",
            "name": new GameText("Flying Worm"),
            "kills": 3657261988008831,
            "crystalSkulls": 54,
            "dropOdds": 21550770.75953629
        }),
        new CelestialSkullTaskRepoRowBase(46, <CelestialSkullTaskRepoRowModel>{
            "number": 47,
            "claimed": 46,
            "monster": "w4b3",
            "name": new GameText("Gelatinous Cuboid"),
            "kills": 4388714385610597,
            "crystalSkulls": 55,
            "dropOdds": 24783386.373466734
        }),
        new CelestialSkullTaskRepoRowBase(47, <CelestialSkullTaskRepoRowModel>{
            "number": 48,
            "claimed": 47,
            "monster": "w4b4",
            "name": new GameText("Choccie"),
            "kills": 5266457262732716,
            "crystalSkulls": 56,
            "dropOdds": 28500894.329486743
        }),
        new CelestialSkullTaskRepoRowBase(48, <CelestialSkullTaskRepoRowModel>{
            "number": 49,
            "claimed": 48,
            "monster": "w4b5",
            "name": new GameText("Biggole Wurm"),
            "kills": 6319748715279259,
            "crystalSkulls": 57,
            "dropOdds": 32776028.47890975
        }),
        new CelestialSkullTaskRepoRowBase(49, <CelestialSkullTaskRepoRowModel>{
            "number": 50,
            "claimed": 49,
            "monster": "w4c1",
            "name": new GameText("Clammie"),
            "kills": 7583698458335111,
            "crystalSkulls": 58,
            "dropOdds": 37692432.750746205
        }),
        new CelestialSkullTaskRepoRowBase(50, <CelestialSkullTaskRepoRowModel>{
            "number": 51,
            "claimed": 50,
            "monster": "w4c2",
            "name": new GameText("Octodar"),
            "kills": 9100438150002134.0,
            "crystalSkulls": 61,
            "dropOdds": 43346297.66335814
        }),
        new CelestialSkullTaskRepoRowBase(51, <CelestialSkullTaskRepoRowModel>{
            "number": 52,
            "claimed": 51,
            "monster": "w4c3",
            "name": new GameText("Flombeige"),
            "kills": 1.092052578000256e+16,
            "crystalSkulls": 62,
            "dropOdds": 49848242.312861845
        }),
        new CelestialSkullTaskRepoRowBase(52, <CelestialSkullTaskRepoRowModel>{
            "number": 53,
            "claimed": 52,
            "monster": "w4c4",
            "name": new GameText("Stilted Seeker"),
            "kills": 1.310463093600307e+16,
            "crystalSkulls": 63,
            "dropOdds": 57325478.65979113
        }),
        new CelestialSkullTaskRepoRowBase(53, <CelestialSkullTaskRepoRowModel>{
            "number": 54,
            "claimed": 53,
            "monster": "w5a1",
            "name": new GameText("Suggma"),
            "kills": 1.5725557123203684e+16,
            "crystalSkulls": 64,
            "dropOdds": 65924300.45875979
        }),
        new CelestialSkullTaskRepoRowBase(54, <CelestialSkullTaskRepoRowModel>{
            "number": 55,
            "claimed": 54,
            "monster": "w5a2",
            "name": new GameText("Maccie"),
            "kills": 1.887066854784442e+16,
            "crystalSkulls": 65,
            "dropOdds": 75812945.52757375
        }),
        new CelestialSkullTaskRepoRowBase(55, <CelestialSkullTaskRepoRowModel>{
            "number": 56,
            "claimed": 55,
            "monster": "w5a3",
            "name": new GameText("Mister Brightside"),
            "kills": 2.2644802257413304e+16,
            "crystalSkulls": 66,
            "dropOdds": 87184887.35670981
        }),
        new CelestialSkullTaskRepoRowBase(56, <CelestialSkullTaskRepoRowModel>{
            "number": 57,
            "claimed": 56,
            "monster": "w5a4",
            "name": new GameText("Cheese Nub"),
            "kills": 2.7173762708895964e+16,
            "crystalSkulls": 67,
            "dropOdds": 100262620.46021627
        }),
        new CelestialSkullTaskRepoRowBase(57, <CelestialSkullTaskRepoRowModel>{
            "number": 58,
            "claimed": 57,
            "monster": "w5a5",
            "name": new GameText("Stiltmole"),
            "kills": 3.2608515250675156e+16,
            "crystalSkulls": 68,
            "dropOdds": 115302013.5292487
        }),
        new CelestialSkullTaskRepoRowBase(58, <CelestialSkullTaskRepoRowModel>{
            "number": 59,
            "claimed": 58,
            "monster": "w5b1",
            "name": new GameText("Molti"),
            "kills": 3.9130218300810184e+16,
            "crystalSkulls": 69,
            "dropOdds": 132597315.558636
        }),
        new CelestialSkullTaskRepoRowBase(59, <CelestialSkullTaskRepoRowModel>{
            "number": 60,
            "claimed": 59,
            "monster": "w5b2",
            "name": new GameText("Purgatory Stalker"),
            "kills": 4.6956261960972216e+16,
            "crystalSkulls": 70,
            "dropOdds": 152486912.89243138
        }),
        new CelestialSkullTaskRepoRowBase(60, <CelestialSkullTaskRepoRowModel>{
            "number": 61,
            "claimed": 60,
            "monster": "w5b3",
            "name": new GameText("Citringe"),
            "kills": 5.6347514353166664e+16,
            "crystalSkulls": 73,
            "dropOdds": 175359949.82629606
        }),
        new CelestialSkullTaskRepoRowBase(61, <CelestialSkullTaskRepoRowModel>{
            "number": 62,
            "claimed": 61,
            "monster": "w5b4",
            "name": new GameText("Lampar"),
            "kills": 6.761701722379999e+16,
            "crystalSkulls": 74,
            "dropOdds": 201663942.3002405
        }),
        new CelestialSkullTaskRepoRowBase(62, <CelestialSkullTaskRepoRowModel>{
            "number": 63,
            "claimed": 62,
            "monster": "w5b5",
            "name": new GameText("Fire Spirit"),
            "kills": 8.114042066855998e+16,
            "crystalSkulls": 75,
            "dropOdds": 231913533.64527655
        }),
        new CelestialSkullTaskRepoRowBase(63, <CelestialSkullTaskRepoRowModel>{
            "number": 64,
            "claimed": 63,
            "monster": "w5b6",
            "name": new GameText("Biggole Mole"),
            "kills": 9.736850480227197e+16,
            "crystalSkulls": 76,
            "dropOdds": 266700563.69206798
        }),
        new CelestialSkullTaskRepoRowBase(64, <CelestialSkullTaskRepoRowModel>{
            "number": 65,
            "claimed": 64,
            "monster": "w5c1",
            "name": new GameText("Crawler"),
            "kills": 1.1684220576272637e+17,
            "crystalSkulls": 77,
            "dropOdds": 306705648.24587816
        }),
        new CelestialSkullTaskRepoRowBase(65, <CelestialSkullTaskRepoRowModel>{
            "number": 66,
            "claimed": 65,
            "monster": "w5c2",
            "name": new GameText("Tremor Wurm"),
            "kills": 1.4021064691527165e+17,
            "crystalSkulls": 78,
            "dropOdds": 352711495.48275983
        }),
        new CelestialSkullTaskRepoRowBase(66, <CelestialSkullTaskRepoRowModel>{
            "number": 67,
            "claimed": 66,
            "monster": "w6a1",
            "name": new GameText("Sprout Spirit"),
            "kills": 1.6825277629832595e+17,
            "crystalSkulls": 79,
            "dropOdds": 405618219.8051738
        }),
        new CelestialSkullTaskRepoRowBase(67, <CelestialSkullTaskRepoRowModel>{
            "number": 68,
            "claimed": 67,
            "monster": "w6a2",
            "name": new GameText("Ricecake"),
            "kills": 2.0190333155799117e+17,
            "crystalSkulls": 80,
            "dropOdds": 466460952.77594984
        }),
        new CelestialSkullTaskRepoRowBase(68, <CelestialSkullTaskRepoRowModel>{
            "number": 69,
            "claimed": 68,
            "monster": "w6a3",
            "name": new GameText("River Spirit"),
            "kills": 2.4228399786958938e+17,
            "crystalSkulls": 81,
            "dropOdds": 536430095.6923423
        }),
        new CelestialSkullTaskRepoRowBase(69, <CelestialSkullTaskRepoRowModel>{
            "number": 70,
            "claimed": 69,
            "monster": "w6a4",
            "name": new GameText("Baby Troll"),
            "kills": 2.9074079744350726e+17,
            "crystalSkulls": 82,
            "dropOdds": 616894610.0461936
        }),
        new CelestialSkullTaskRepoRowBase(70, <CelestialSkullTaskRepoRowModel>{
            "number": 71,
            "claimed": 70,
            "monster": "w6a5",
            "name": new GameText("Woodlin Spirit"),
            "kills": 3.488889569322087e+17,
            "crystalSkulls": 85,
            "dropOdds": 709428801.5531226
        }),
        new CelestialSkullTaskRepoRowBase(71, <CelestialSkullTaskRepoRowModel>{
            "number": 72,
            "claimed": 71,
            "monster": "w6b1",
            "name": new GameText("Bamboo Spirit"),
            "kills": 4.186667483186504e+17,
            "crystalSkulls": 86,
            "dropOdds": 815843121.786091
        }),
        new CelestialSkullTaskRepoRowBase(72, <CelestialSkullTaskRepoRowModel>{
            "number": 73,
            "claimed": 72,
            "monster": "w6b2",
            "name": new GameText("Lantern Spirit"),
            "kills": 5.024000979823804e+17,
            "crystalSkulls": 87,
            "dropOdds": 938219590.0540045
        }),
        new CelestialSkullTaskRepoRowBase(73, <CelestialSkullTaskRepoRowModel>{
            "number": 74,
            "claimed": 73,
            "monster": "w6b3",
            "name": new GameText("Mama Troll"),
            "kills": 6.028801175788566e+17,
            "crystalSkulls": 88,
            "dropOdds": 1078952528.562105
        }),
        new CelestialSkullTaskRepoRowBase(74, <CelestialSkullTaskRepoRowModel>{
            "number": 75,
            "claimed": 74,
            "monster": "w6b4",
            "name": new GameText("Leek Spirit"),
            "kills": 7.234561410946278e+17,
            "crystalSkulls": 89,
            "dropOdds": 1240795407.8464208
        }),
        new CelestialSkullTaskRepoRowBase(75, <CelestialSkullTaskRepoRowModel>{
            "number": 76,
            "claimed": 75,
            "monster": "w6c1",
            "name": new GameText("Ceramic Spirit"),
            "kills": 8.681473693135533e+17,
            "crystalSkulls": 90,
            "dropOdds": 1426914719.0233839
        }),
        new CelestialSkullTaskRepoRowBase(76, <CelestialSkullTaskRepoRowModel>{
            "number": 77,
            "claimed": 76,
            "monster": "w6c2",
            "name": new GameText("Skydoggie Spirit"),
            "kills": 1.0417768431762638e+18,
            "crystalSkulls": 91,
            "dropOdds": 1640951926.8768911
        }),
        new CelestialSkullTaskRepoRowBase(77, <CelestialSkullTaskRepoRowModel>{
            "number": 78,
            "claimed": 77,
            "monster": "w6d1",
            "name": new GameText("Royal Egg"),
            "kills": 1.2501322118115167e+18,
            "crystalSkulls": 92,
            "dropOdds": 1887094715.9084246
        }),
        new CelestialSkullTaskRepoRowBase(78, <CelestialSkullTaskRepoRowModel>{
            "number": 79,
            "claimed": 78,
            "monster": "w6d2",
            "name": new GameText("Minichief Spirit"),
            "kills": 1.50015865417382e+18,
            "crystalSkulls": 93,
            "dropOdds": 2170158923.294688
        }),
        new CelestialSkullTaskRepoRowBase(79, <CelestialSkullTaskRepoRowModel>{
            "number": 80,
            "claimed": 79,
            "monster": "w6d3",
            "name": new GameText("Samurai Guardian"),
            "kills": 1.8001903850085837e+18,
            "crystalSkulls": 94,
            "dropOdds": 2495682761.7888913
        }),
        new CelestialSkullTaskRepoRowBase(80, <CelestialSkullTaskRepoRowModel>{
            "number": 81,
            "claimed": 80,
            "monster": "w7a1",
            "name": new GameText("Equinox Broadbass"),
            "kills": 2.1602284620103007e+18,
            "crystalSkulls": 97,
            "dropOdds": 2870035176.0572248
        }),
        new CelestialSkullTaskRepoRowBase(81, <CelestialSkullTaskRepoRowModel>{
            "number": 82,
            "claimed": 81,
            "monster": "w7a2",
            "name": new GameText("Doodlefish"),
            "kills": 2.59227415441236e+18,
            "crystalSkulls": 98,
            "dropOdds": 3300540452.465808
        }),
        new CelestialSkullTaskRepoRowBase(82, <CelestialSkullTaskRepoRowModel>{
            "number": 83,
            "claimed": 82,
            "monster": "w7a3",
            "name": new GameText("Eamsy Earl"),
            "kills": 3.110728985294832e+18,
            "crystalSkulls": 99,
            "dropOdds": 3795621520.335679
        }),
        new CelestialSkullTaskRepoRowBase(83, <CelestialSkullTaskRepoRowModel>{
            "number": 84,
            "claimed": 83,
            "monster": "w7a4",
            "name": new GameText("Shellslug"),
            "kills": 3.7328747823537987e+18,
            "crystalSkulls": 100,
            "dropOdds": 4364964748.38603
        }),
        new CelestialSkullTaskRepoRowBase(84, <CelestialSkullTaskRepoRowModel>{
            "number": 85,
            "claimed": 84,
            "monster": "w7a5",
            "name": new GameText("Balloonfish"),
            "kills": 4.4794497388245586e+18,
            "crystalSkulls": 101,
            "dropOdds": 5019709460.643934
        }),
        new CelestialSkullTaskRepoRowBase(85, <CelestialSkullTaskRepoRowModel>{
            "number": 86,
            "claimed": 85,
            "monster": "w7a6",
            "name": new GameText("Noble Clam"),
            "kills": 5.37533968658947e+18,
            "crystalSkulls": 102,
            "dropOdds": 5772665879.740524
        }),
        new CelestialSkullTaskRepoRowBase(86, <CelestialSkullTaskRepoRowModel>{
            "number": 87,
            "claimed": 86,
            "monster": "w7a7",
            "name": new GameText("Litterfish"),
            "kills": 6.450407623907364e+18,
            "crystalSkulls": 103,
            "dropOdds": 6638565761.701603
        }),
        new CelestialSkullTaskRepoRowBase(87, <CelestialSkullTaskRepoRowModel>{
            "number": 88,
            "claimed": 87,
            "monster": "w7a8",
            "name": new GameText("Pufferblob"),
            "kills": 7.740489148688836e+18,
            "crystalSkulls": 104,
            "dropOdds": 7634350625.956842
        }),
        new CelestialSkullTaskRepoRowBase(88, <CelestialSkullTaskRepoRowModel>{
            "number": 89,
            "claimed": 88,
            "monster": "w7a9",
            "name": new GameText("Demonblub"),
            "kills": 9.288586978426604e+18,
            "crystalSkulls": 105,
            "dropOdds": 8779503219.850368
        }),
        new CelestialSkullTaskRepoRowBase(89, <CelestialSkullTaskRepoRowModel>{
            "number": 90,
            "claimed": 89,
            "monster": "w7a10",
            "name": new GameText("Spearfish"),
            "kills": 1.1146304374111922e+19,
            "crystalSkulls": 106,
            "dropOdds": 10096428702.827923
        }),
        new CelestialSkullTaskRepoRowBase(90, <CelestialSkullTaskRepoRowModel>{
            "number": 91,
            "claimed": 90,
            "monster": "w7a11",
            "name": new GameText("Coralcave Crab"),
            "kills": 1.3375565248934308e+19,
            "crystalSkulls": 109,
            "dropOdds": 11610893008.25211
        }),
        new CelestialSkullTaskRepoRowBase(91, <CelestialSkullTaskRepoRowModel>{
            "number": 92,
            "claimed": 91,
            "monster": "w7a12",
            "name": new GameText("Coralcave Guardian"),
            "kills": 1.6050678298721167e+19,
            "crystalSkulls": 110,
            "dropOdds": 13352526959.489925
        }),
        new CelestialSkullTaskRepoRowBase(92, <CelestialSkullTaskRepoRowModel>{
            "number": 93,
            "claimed": 92,
            "monster": "w7b1",
            "name": new GameText("Trench Fish"),
            "kills": 1.92608139584654e+19,
            "crystalSkulls": 111,
            "dropOdds": 15355406003.413412
        }),
        new CelestialSkullTaskRepoRowBase(93, <CelestialSkullTaskRepoRowModel>{
            "number": 94,
            "claimed": 93,
            "monster": "w7b2",
            "name": new GameText("Boomy Mine"),
            "kills": 2.311297675015848e+19,
            "crystalSkulls": 112,
            "dropOdds": 17658716903.925423
        }),
        new CelestialSkullTaskRepoRowBase(94, <CelestialSkullTaskRepoRowModel>{
            "number": 95,
            "claimed": 94,
            "monster": "w7b3",
            "name": new GameText("Pirate Underling"),
            "kills": 2.773557210019018e+19,
            "crystalSkulls": 113,
            "dropOdds": 20307524439.514236
        }),
        new CelestialSkullTaskRepoRowBase(95, <CelestialSkullTaskRepoRowModel>{
            "number": 96,
            "claimed": 95,
            "monster": "w7b11",
            "name": new GameText("Pirate Deckhand"),
            "kills": 3.3282686520228213e+19,
            "crystalSkulls": 114,
            "dropOdds": 23353653105.44137
        }),
        new CelestialSkullTaskRepoRowBase(96, <CelestialSkullTaskRepoRowModel>{
            "number": 97,
            "claimed": 96,
            "monster": "w7b12",
            "name": new GameText("Dreadnaught Captain"),
            "kills": 3.993922382427385e+19,
            "crystalSkulls": 115,
            "dropOdds": 26856701071.257572
        }),
        new CelestialSkullTaskRepoRowBase(97, <CelestialSkullTaskRepoRowModel>{
            "number": 98,
            "claimed": 97,
            "monster": "w7b4",
            "name": new GameText("Eggroll"),
            "kills": 4.792706858912862e+19,
            "crystalSkulls": 116,
            "dropOdds": 30885206231.946205
        }),
        new CelestialSkullTaskRepoRowBase(98, <CelestialSkullTaskRepoRowModel>{
            "number": 99,
            "claimed": 98,
            "monster": "w7b5",
            "name": new GameText("Jellofish"),
            "kills": 5.751248230695434e+19,
            "crystalSkulls": 117,
            "dropOdds": 35517987166.73814
        }),
        new CelestialSkullTaskRepoRowBase(99, <CelestialSkullTaskRepoRowModel>{
            "number": 100,
            "claimed": 99,
            "monster": "w7b6",
            "name": new GameText("Kelpfish"),
            "kills": 6.901497876834521e+19,
            "crystalSkulls": 118,
            "dropOdds": 40845685241.748856
        }),
        new CelestialSkullTaskRepoRowBase(100, <CelestialSkullTaskRepoRowModel>{
            "number": 101,
            "claimed": 100,
            "monster": "w7b7",
            "name": new GameText("Mantaray"),
            "kills": 8.281797452201425e+19,
            "crystalSkulls": 121,
            "dropOdds": 46972538028.01117
        }),
        new CelestialSkullTaskRepoRowBase(101, <CelestialSkullTaskRepoRowModel>{
            "number": 102,
            "claimed": 101,
            "monster": "w7b8",
            "name": new GameText("Glowfish"),
            "kills": 9.938156942641709e+19,
            "crystalSkulls": 122,
            "dropOdds": 54018418732.212845
        }),
        new CelestialSkullTaskRepoRowBase(102, <CelestialSkullTaskRepoRowModel>{
            "number": 103,
            "claimed": 102,
            "monster": "w7b9",
            "name": new GameText("Ancientfish"),
            "kills": 1.1925788331170051e+20,
            "crystalSkulls": 123,
            "dropOdds": 62121181542.04477
        }),
        new CelestialSkullTaskRepoRowBase(103, <CelestialSkullTaskRepoRowModel>{
            "number": 104,
            "claimed": 103,
            "monster": "w7b10",
            "name": new GameText("Magni Pufferfin"),
            "kills": 1.431094599740406e+20,
            "crystalSkulls": 124,
            "dropOdds": 71439358773.35149
        })    
]
}
