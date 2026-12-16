import { SkillingNodeModel } from '../model/skillingNodeModel';

export class SkillingNodeBase { constructor(public index: number, public data: SkillingNodeModel) { } }



export const initSkillingNodeRepo = () => {
    return [    
        new SkillingNodeBase(0, <SkillingNodeModel>{
            "id": "Copper",
            "skill": "MINING",
            "name": "Copper",
            "defence": 25,
            "exp": 2,
            "firstChance": 7,
            "everyHit": 250,
            "moreItems": [
                4000,
                20250,
                64000
            ],
            "areas": [
                "Tunnels Entrance"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(1, <SkillingNodeModel>{
            "id": "Iron",
            "skill": "MINING",
            "name": "Iron",
            "defence": 140,
            "exp": 5,
            "firstChance": 35,
            "everyHit": 1399,
            "moreItems": [
                22400,
                113400,
                358400
            ],
            "areas": [
                "Freefall Caverns"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(2, <SkillingNodeModel>{
            "id": "Gold",
            "skill": "MINING",
            "name": "Gold",
            "defence": 1000,
            "exp": 10,
            "firstChance": 250,
            "everyHit": 9991,
            "moreItems": [
                160000,
                810000,
                2560000
            ],
            "areas": [
                "Freefall Caverns"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(3, <SkillingNodeModel>{
            "id": "Plat",
            "skill": "MINING",
            "name": "Plat",
            "defence": 7500,
            "exp": 30,
            "firstChance": 1875,
            "everyHit": 74933,
            "moreItems": [
                1200000,
                6075000,
                19200000
            ],
            "areas": [
                "The Ol' Straightaway",
                "Igloo's Basement"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(4, <SkillingNodeModel>{
            "id": "Dementia",
            "skill": "MINING",
            "name": "Dementia",
            "defence": 40000,
            "exp": 55,
            "firstChance": 10000,
            "everyHit": 399638,
            "moreItems": [
                6400000,
                32400000,
                102400000
            ],
            "areas": [
                "The Ol' Straightaway"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(5, <SkillingNodeModel>{
            "id": "Void",
            "skill": "MINING",
            "name": "Void",
            "defence": 100000,
            "exp": 185,
            "firstChance": 25000,
            "everyHit": 999095,
            "moreItems": [
                16000000,
                81000000,
                256000000
            ],
            "areas": [
                "Echoing Egress"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(6, <SkillingNodeModel>{
            "id": "Lustre",
            "skill": "MINING",
            "name": "Lustre",
            "defence": 250000,
            "exp": 250,
            "firstChance": 62500,
            "everyHit": 2497738,
            "moreItems": [
                40000000,
                202500000,
                640000000
            ],
            "areas": [
                "Echoing Egress"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(7, <SkillingNodeModel>{
            "id": "Starfire",
            "skill": "MINING",
            "name": "Starfire",
            "defence": 1000000,
            "exp": 500,
            "firstChance": 250000,
            "everyHit": 9990949,
            "moreItems": [
                160000000,
                810000000,
                2560000000
            ],
            "areas": [
                "Slip Slidy Ledges"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(8, <SkillingNodeModel>{
            "id": "Dreadlo",
            "skill": "MINING",
            "name": "Dreadlo",
            "defence": 5000000,
            "exp": 850,
            "firstChance": 1250000,
            "everyHit": 49954743,
            "moreItems": [
                800000000,
                4050000000,
                12800000000
            ],
            "areas": [
                "Slip Slidy Ledges"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(9, <SkillingNodeModel>{
            "id": "Godshard",
            "skill": "MINING",
            "name": "Godshard",
            "defence": 40000000,
            "exp": 1600,
            "firstChance": 10000000,
            "everyHit": 399637938,
            "moreItems": [
                6400000000,
                32400000000,
                102400000000
            ],
            "areas": [
                "Motherlode Pit"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(10, <SkillingNodeModel>{
            "id": "Prehistrium",
            "skill": "MINING",
            "name": "Prehistrium",
            "defence": 1200000000,
            "exp": 5000,
            "firstChance": 300000000,
            "everyHit": 11989138125,
            "moreItems": [
                192000000000,
                972000000000,
                3072000000000
            ],
            "areas": [
                "Balloon Bay"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(11, <SkillingNodeModel>{
            "id": "Ore1",
            "skill": "MINING",
            "name": "Sparkie",
            "defence": 75000000000,
            "exp": 10000000,
            "firstChance": 18750000000,
            "everyHit": 749321132813,
            "moreItems": [
                12000000000000,
                60750000000000,
                192000000000000
            ],
            "areas": [
                "Firespark Gulch"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(12, <SkillingNodeModel>{
            "id": "Ore2",
            "skill": "MINING",
            "name": "Flintil",
            "defence": 2000000000000,
            "exp": 25000000,
            "firstChance": 500000000000,
            "everyHit": 19981896875000,
            "moreItems": [
                320000000000000,
                1620000000000000,
                5119999999999999
            ],
            "areas": [
                "Firespark Gulch"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(13, <SkillingNodeModel>{
            "id": "Ore3",
            "skill": "MINING",
            "name": "Lunarite",
            "defence": 600000000000000,
            "exp": 100000000,
            "firstChance": 150000000000000,
            "everyHit": 5994569062499999,
            "moreItems": [
                95999999999999977,
                485999999999999905,
                1535999999999999617
            ],
            "areas": [
                "Astronomer Passageway"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(14, <SkillingNodeModel>{
            "id": "Ore4",
            "skill": "MINING",
            "name": "Celestium",
            "defence": 1e+16,
            "exp": 500000000,
            "firstChance": 2500000000000000,
            "everyHit": 99909484374999977,
            "moreItems": [
                1599999999999999617,
                8099999999999997440,
                25599999999999993857
            ],
            "areas": [
                "Astronomer Passageway"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(15, <SkillingNodeModel>{
            "id": "Ore5",
            "skill": "MINING",
            "name": "Faberge",
            "defence": 3e+18,
            "exp": 4000000000,
            "firstChance": 749999999999999936,
            "everyHit": 29972845312499992577,
            "moreItems": [
                479999999999999836160,
                2429999999999999213568,
                7679999999999997378560
            ],
            "areas": [
                "Dwarven Upper Village"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(16, <SkillingNodeModel>{
            "id": "Ore6",
            "skill": "MINING",
            "name": "Vampirium",
            "defence": 5e+23,
            "exp": 30000000000,
            "firstChance": 124999999999999989514240,
            "everyHit": 4995474218749998261075969,
            "moreItems": [
                79999999999999964298084353,
                404999999999999829459599361,
                1279999999999999428769349633
            ],
            "areas": [
                "Dwarven Upper Village"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(17, <SkillingNodeModel>{
            "id": "Ore7",
            "skill": "MINING",
            "name": "Glausse",
            "defence": 2.5e+28,
            "exp": 250000000000,
            "firstChance": 6249999999999998914816114689,
            "everyHit": 249773710937499900538263699456,
            "moreItems": [
                3999999999999998672163615801344,
                20249999999999992169520584196097,
                63999999999999978754617852821504
            ],
            "areas": [
                "Dwarven Lower Village"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(18, <SkillingNodeModel>{
            "id": "Ore8",
            "skill": "MINING",
            "name": "Evermere",
            "defence": 7.5e+31,
            "exp": 1000000000000,
            "firstChance": 18749999999999998754355599638528,
            "everyHit": 749321132812499799990295458742272,
            "moreItems": [
                11999999999999995888138258023972864,
                60749999999999982138061286801408000,
                191999999999999934210212128383565824
            ],
            "areas": [
                "Dwarven Lower Village",
                "Blunder Mountain Core"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(19, <SkillingNodeModel>{
            "id": "Ore9",
            "skill": "MINING",
            "name": "Molt",
            "defence": 1e+38,
            "exp": 5000000000000,
            "firstChance": 24999999999999997076019214429185900545,
            "everyHit": 999094843749999654349882565439105531904,
            "moreItems": [
                15999999999999995408569203101763333259264,
                80999999999999973809124905392018261278721,
                255999999999999926537107249628213332148224
            ],
            "areas": [
                "Crimsondrop Cave"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(20, <SkillingNodeModel>{
            "id": "Ore10",
            "skill": "MINING",
            "name": "Bauble",
            "defence": 9e+44,
            "exp": 60000000000000,
            "firstChance": 224999999999999980233981904807282144807223297,
            "everyHit": 8991853593749997920415859956293679495191199744,
            "moreItems": [
                143999999999999964532037614968531345735965212673,
                728999999999999748821181512883228753224592785409,
                2303999999999999432512601839496501531775443402753
            ],
            "areas": [
                "Crimsondrop Cave"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(21, <SkillingNodeModel>{
            "id": "Ore11",
            "skill": "MINING",
            "name": "Gemerald",
            "defence": 2e+48,
            "exp": 500000000000000,
            "firstChance": 499999999999999981358102315234757829422521253889,
            "everyHit": 19981896874999995128552192568948685871742122459137,
            "moreItems": [
                319999999999999920569326320797485839933961322627072,
                1619999999999999583603398138066496086206814290444288,
                5119999999999998729109221132759773438943381162033152
            ],
            "areas": [
                "Glistening Gallows"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(22, <SkillingNodeModel>{
            "id": "Ore12",
            "skill": "MINING",
            "name": "Topazium",
            "defence": 4e+54,
            "exp": 1250000000000000,
            "firstChance": 999999999999999993220948674361627976461708441944064000,
            "everyHit": 39963793749999995175081816042612987003457392073011888128,
            "moreItems": [
                639999999999999875882013995421102765827631586861790527488,
                3239999999999999592155669616587457076269130524273615568897,
                10239999999999998014112223926737644253242105389788648439808
            ],
            "areas": [
                "Glistening Gallows"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(23, <SkillingNodeModel>{
            "id": "Ore13",
            "skill": "MINING",
            "name": "Quartz",
            "defence": 5e+63,
            "exp": 7500000000000000,
            "firstChance": 1249999999999999935306671428636563702646270294317267454972133377,
            "everyHit": 49954742187499991096761945128849537020064705970753040296936734721,
            "moreItems": [
                799999999999999759832047037324603893992475738948560497975339515904,
                4049999999999998740304689006528719667226363446938596931322180009985,
                12799999999999996157312752597193662303879611823176967967605432254464
            ],
            "areas": [
                "Blunder Mountain Core"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(24, <SkillingNodeModel>{
            "id": "Ore14",
            "skill": "MINING",
            "name": "Behemoure",
            "defence": 1e+69,
            "exp": 5e+16,
            "firstChance": 249999999999999994187616269352795369690421303188049494836753754750976,
            "everyHit": 9990948437499998103928835715924518535958727845549440299040418429927424,
            "moreItems": [
                159999999999999974825136840263345019585011253936023106033174692470194176,
                809999999999999891708449514656794891128457312429981769527185907925385216,
                2559999999999999597202189444213520313360180062976369696530795079523106816
            ],
            "areas": [
                "Blunder Mountain Core"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(25, <SkillingNodeModel>{
            "id": "Marble",
            "skill": "MINING",
            "name": "Marble",
            "defence": 2000000,
            "exp": 800,
            "firstChance": 500000,
            "everyHit": 19981897,
            "moreItems": [
                320000000,
                1620000000,
                5120000000
            ],
            "areas": [
                "Equinox Valley"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(26, <SkillingNodeModel>{
            "id": "Motherlode",
            "skill": "MINING",
            "name": "Motherlode",
            "defence": 30000,
            "exp": 150,
            "firstChance": 7500,
            "everyHit": 299729,
            "moreItems": [
                4800000,
                24300000,
                76800000
            ],
            "areas": [
                "The Hole"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(27, <SkillingNodeModel>{
            "id": "OakTree",
            "skill": "CHOPPIN",
            "name": "Oak Tree",
            "defence": 10,
            "exp": 2,
            "firstChance": 3,
            "everyHit": 100,
            "moreItems": [
                1600,
                8100,
                25600
            ],
            "areas": [
                "Spore Meadows"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(28, <SkillingNodeModel>{
            "id": "BirchTree",
            "skill": "CHOPPIN",
            "name": "Birch Tree",
            "defence": 40,
            "exp": 6,
            "firstChance": 10,
            "everyHit": 400,
            "moreItems": [
                6400,
                32400,
                102400
            ],
            "areas": [
                "Valley Of The Beans"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(29, <SkillingNodeModel>{
            "id": "JungleTree",
            "skill": "CHOPPIN",
            "name": "Jungle Tree",
            "defence": 120,
            "exp": 12,
            "firstChance": 30,
            "everyHit": 1199,
            "moreItems": [
                19200,
                97200,
                307200
            ],
            "areas": [
                "Vegetable Patch",
                "Grandfrog's Gazebo"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(30, <SkillingNodeModel>{
            "id": "ForestTree",
            "skill": "CHOPPIN",
            "name": "Forest Tree",
            "defence": 400,
            "exp": 20,
            "firstChance": 100,
            "everyHit": 3997,
            "moreItems": [
                64000,
                324000,
                1024000
            ],
            "areas": [
                "Tucked Away"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(31, <SkillingNodeModel>{
            "id": "PalmTree",
            "skill": "CHOPPIN",
            "name": "Palm Tree",
            "defence": 1000,
            "exp": 32,
            "firstChance": 250,
            "everyHit": 9991,
            "moreItems": [
                160000,
                810000,
                2560000
            ],
            "areas": [
                "Dessert Dunes"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(32, <SkillingNodeModel>{
            "id": "ToiletTree",
            "skill": "CHOPPIN",
            "name": "Toilet Tree",
            "defence": 3500,
            "exp": 50,
            "firstChance": 875,
            "everyHit": 34969,
            "moreItems": [
                560000,
                2835000,
                8960000
            ],
            "areas": [
                "Ploppy Sewers"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(33, <SkillingNodeModel>{
            "id": "StumpTree",
            "skill": "CHOPPIN",
            "name": "Stump Tree",
            "defence": 10000,
            "exp": 90,
            "firstChance": 2500,
            "everyHit": 99910,
            "moreItems": [
                1600000,
                8100000,
                25600000
            ],
            "areas": [
                "Hollowed Trunk"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(34, <SkillingNodeModel>{
            "id": "SaharanFoal",
            "skill": "CHOPPIN",
            "name": "Saharan Foal",
            "defence": 15000,
            "exp": 150,
            "firstChance": 3750,
            "everyHit": 149865,
            "moreItems": [
                2400000,
                12150000,
                38400000
            ],
            "areas": [
                "Steep Sheep Ledge"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(35, <SkillingNodeModel>{
            "id": "Tree7",
            "skill": "CHOPPIN",
            "name": "Wispy Tree",
            "defence": 30000,
            "exp": 275,
            "firstChance": 7500,
            "everyHit": 299729,
            "moreItems": [
                4800000,
                24300000,
                76800000
            ],
            "areas": [
                "Waterlogged Entrance",
                "Igloo's Basement"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(36, <SkillingNodeModel>{
            "id": "AlienTree",
            "skill": "CHOPPIN",
            "name": "Alien Tree",
            "defence": 70000,
            "exp": 500,
            "firstChance": 17500,
            "everyHit": 699367,
            "moreItems": [
                11200000,
                56700000,
                179200000
            ],
            "areas": [
                "Outskirts of Fallstar Isle"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(37, <SkillingNodeModel>{
            "id": "Tree8",
            "skill": "CHOPPIN",
            "name": "Cubed Tree",
            "defence": 150000,
            "exp": 1250,
            "firstChance": 37500,
            "everyHit": 1498643,
            "moreItems": [
                24000000,
                121500000,
                384000000
            ],
            "areas": [
                "Standstill Plains",
                "OJ Bay"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(38, <SkillingNodeModel>{
            "id": "Tree9",
            "skill": "CHOPPIN",
            "name": "Maple Tree",
            "defence": 600000,
            "exp": 2500,
            "firstChance": 150000,
            "everyHit": 5994570,
            "moreItems": [
                96000000,
                486000000,
                1536000000
            ],
            "areas": [
                "The Killer Roundabout"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(39, <SkillingNodeModel>{
            "id": "Tree10",
            "skill": "CHOPPIN",
            "name": "Dandelioli Tree",
            "defence": 2500000,
            "exp": 6600,
            "firstChance": 625000,
            "everyHit": 24977372,
            "moreItems": [
                400000000,
                2025000000,
                6400000000
            ],
            "areas": [
                "Erruption River"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(40, <SkillingNodeModel>{
            "id": "Tree11",
            "skill": "CHOPPIN",
            "name": "Equinox Willow",
            "defence": 4200000,
            "exp": 8500,
            "firstChance": 1050000,
            "everyHit": 41961984,
            "moreItems": [
                672000000,
                3402000000,
                10752000000
            ],
            "areas": [
                "Equinox Valley"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(41, <SkillingNodeModel>{
            "id": "Tree12",
            "skill": "CHOPPIN",
            "name": "Bamboo",
            "defence": 25000000,
            "exp": 15000,
            "firstChance": 6250000,
            "everyHit": 249773711,
            "moreItems": [
                4000000000,
                20250000000,
                64000000000
            ],
            "areas": [
                "Irrigation Station"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(42, <SkillingNodeModel>{
            "id": "Tree13",
            "skill": "CHOPPIN",
            "name": "Effervescent Eucalyptus",
            "defence": 125000000,
            "exp": 32000,
            "firstChance": 31250000,
            "everyHit": 1248868555,
            "moreItems": [
                20000000000,
                101250000000,
                320000000000
            ],
            "areas": [
                "Dozey Dogpark"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(43, <SkillingNodeModel>{
            "id": "Tree14",
            "skill": "CHOPPIN",
            "name": "Ancient Seaweed",
            "defence": 2000000000,
            "exp": 150000,
            "firstChance": 500000000,
            "everyHit": 19981896875,
            "moreItems": [
                320000000000,
                1620000000000,
                5120000000000
            ],
            "areas": [
                "Doodle Reef"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(44, <SkillingNodeModel>{
            "id": "MotherlodeTREE",
            "skill": "CHOPPIN",
            "name": "Evertree",
            "defence": 30000,
            "exp": 32000,
            "firstChance": 7500,
            "everyHit": 299729,
            "moreItems": [
                4800000,
                24300000,
                76800000
            ],
            "areas": [
                "The Hole"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(45, <SkillingNodeModel>{
            "id": "Bug1",
            "skill": "CATCHING",
            "name": "Flies",
            "defence": 10,
            "exp": 2,
            "firstChance": 3,
            "everyHit": 100,
            "moreItems": [
                1600,
                8100,
                25600
            ],
            "areas": [
                "Jar Bridge"
            ],
            "nest": "Fly Nest"
        }),
        new SkillingNodeBase(46, <SkillingNodeModel>{
            "id": "Bug2",
            "skill": "CATCHING",
            "name": "Butterflies",
            "defence": 80,
            "exp": 6,
            "firstChance": 20,
            "everyHit": 800,
            "moreItems": [
                12800,
                64800,
                204800
            ],
            "areas": [
                "Bandit Bob's Hideout"
            ],
            "nest": "Butterfly Bar"
        }),
        new SkillingNodeBase(47, <SkillingNodeModel>{
            "id": "Bug3",
            "skill": "CATCHING",
            "name": "Sentient Cereal",
            "defence": 400,
            "exp": 10,
            "firstChance": 100,
            "everyHit": 3997,
            "moreItems": [
                64000,
                324000,
                1024000
            ],
            "areas": [
                "Pincer Plateau"
            ],
            "nest": "Sentient Bowl"
        }),
        new SkillingNodeBase(48, <SkillingNodeModel>{
            "id": "Bug4",
            "skill": "CATCHING",
            "name": "Fruitflies",
            "defence": 2000,
            "exp": 20,
            "firstChance": 500,
            "everyHit": 19982,
            "moreItems": [
                320000,
                1620000,
                5120000
            ],
            "areas": [
                "Up Up Down Down"
            ],
            "nest": "Grocery Bag"
        }),
        new SkillingNodeBase(49, <SkillingNodeModel>{
            "id": "Bug5",
            "skill": "CATCHING",
            "name": "Mosquisnow",
            "defence": 7500,
            "exp": 40,
            "firstChance": 1875,
            "everyHit": 74933,
            "moreItems": [
                1200000,
                6075000,
                19200000
            ],
            "areas": [
                "Mamooooth Mountain"
            ],
            "nest": "Snowden"
        }),
        new SkillingNodeBase(50, <SkillingNodeModel>{
            "id": "Bug6",
            "skill": "CATCHING",
            "name": "Flycicle",
            "defence": 15000,
            "exp": 75,
            "firstChance": 3750,
            "everyHit": 149865,
            "moreItems": [
                2400000,
                12150000,
                38400000
            ],
            "areas": [
                "Overpass of Sound"
            ],
            "nest": "Icicle Nest"
        }),
        new SkillingNodeBase(51, <SkillingNodeModel>{
            "id": "Bug7",
            "skill": "CATCHING",
            "name": "Bumble Bee",
            "defence": 30000,
            "exp": 150,
            "firstChance": 7500,
            "everyHit": 299729,
            "moreItems": [
                4800000,
                24300000,
                76800000
            ],
            "areas": [
                "Jelly Cube Bridge"
            ],
            "nest": "Bee Hive"
        }),
        new SkillingNodeBase(52, <SkillingNodeModel>{
            "id": "Bug8",
            "skill": "CATCHING",
            "name": "Fairy",
            "defence": 100000,
            "exp": 300,
            "firstChance": 25000,
            "everyHit": 999095,
            "moreItems": [
                16000000,
                81000000,
                256000000
            ],
            "areas": [
                "Shelled Shores"
            ],
            "nest": "Fairy Hovel"
        }),
        new SkillingNodeBase(53, <SkillingNodeModel>{
            "id": "Bug9",
            "skill": "CATCHING",
            "name": "Scarab",
            "defence": 300000,
            "exp": 550,
            "firstChance": 75000,
            "everyHit": 2997285,
            "moreItems": [
                48000000,
                243000000,
                768000000
            ],
            "areas": [
                "The Great Molehill"
            ],
            "nest": "Scarab Nest"
        }),
        new SkillingNodeBase(54, <SkillingNodeModel>{
            "id": "Bug10",
            "skill": "CATCHING",
            "name": "Dust Mote",
            "defence": 2000000,
            "exp": 1750,
            "firstChance": 500000,
            "everyHit": 19981897,
            "moreItems": [
                320000000,
                1620000000,
                5120000000
            ],
            "areas": [
                "Mount Doomish"
            ],
            "nest": "Mote Hovel"
        }),
        new SkillingNodeBase(55, <SkillingNodeModel>{
            "id": "Bug11",
            "skill": "CATCHING",
            "name": "Dream Particulate",
            "defence": 6000000,
            "exp": 3500,
            "firstChance": 1500000,
            "everyHit": 59945691,
            "moreItems": [
                960000000,
                4860000000,
                15360000000
            ],
            "areas": [
                "Equinox Valley"
            ],
            "nest": "Equinox Nest"
        }),
        new SkillingNodeBase(56, <SkillingNodeModel>{
            "id": "Bug12",
            "skill": "CATCHING",
            "name": "Ladybug",
            "defence": 25000000,
            "exp": 7500,
            "firstChance": 6250000,
            "everyHit": 249773711,
            "moreItems": [
                4000000000,
                20250000000,
                64000000000
            ],
            "areas": [
                "Troll Playground"
            ],
            "nest": "Ladybug Nest"
        }),
        new SkillingNodeBase(57, <SkillingNodeModel>{
            "id": "Bug13",
            "skill": "CATCHING",
            "name": "Firefly",
            "defence": 150000000,
            "exp": 20000,
            "firstChance": 37500000,
            "everyHit": 1498642266,
            "moreItems": [
                24000000000,
                121500000000,
                384000000000
            ],
            "areas": [
                "Lightway Path"
            ],
            "nest": "Firefly Nest"
        }),
        new SkillingNodeBase(58, <SkillingNodeModel>{
            "id": "Bug15",
            "skill": "CATCHING",
            "name": "Litterbug",
            "defence": 2000000000,
            "exp": 110000,
            "firstChance": 500000000,
            "everyHit": 19981896875,
            "moreItems": [
                320000000000,
                1620000000000,
                5120000000000
            ],
            "areas": [
                "Plastic Basin"
            ],
            "nest": "Litter Nest"
        }),
        new SkillingNodeBase(59, <SkillingNodeModel>{
            "id": "Bug14",
            "skill": "CATCHING",
            "name": "Fractalfly",
            "defence": 30000,
            "exp": 150,
            "firstChance": 7500,
            "everyHit": 299729,
            "moreItems": [
                4800000,
                24300000,
                76800000
            ],
            "areas": [
                "The Hole"
            ],
            "nest": "Fractal Nest"
        }),
        new SkillingNodeBase(60, <SkillingNodeModel>{
            "id": "Spelunking0",
            "skill": "SPELUNKING",
            "name": "Fearful Tunnel",
            "defence": 100,
            "exp": 5,
            "firstChance": 25,
            "everyHit": 1000,
            "moreItems": [
                16000,
                81000,
                256000
            ],
            "areas": [
                "Refraction Bend"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(61, <SkillingNodeModel>{
            "id": "Spelunking1",
            "skill": "SPELUNKING",
            "name": "Decaying Crevasse",
            "defence": 2500,
            "exp": 18,
            "firstChance": 625,
            "everyHit": 24978,
            "moreItems": [
                400000,
                2025000,
                6400000
            ],
            "areas": [
                "Barnacle Curb"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(62, <SkillingNodeModel>{
            "id": "Spelunking2",
            "skill": "SPELUNKING",
            "name": "Buried Church",
            "defence": 100000,
            "exp": 70,
            "firstChance": 25000,
            "everyHit": 999095,
            "moreItems": [
                16000000,
                81000000,
                256000000
            ],
            "areas": [
                "Middle of Nowhere"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(63, <SkillingNodeModel>{
            "id": "Spelunking3",
            "skill": "SPELUNKING",
            "name": "One Way Opening",
            "defence": 2000000,
            "exp": 500,
            "firstChance": 500000,
            "everyHit": 19981897,
            "moreItems": [
                320000000,
                1620000000,
                5120000000
            ],
            "areas": [
                "Coralcave Perimeter"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(64, <SkillingNodeModel>{
            "id": "Spelunking4",
            "skill": "SPELUNKING",
            "name": "Plunder Cranny",
            "defence": 15000000,
            "exp": 1000,
            "firstChance": 3750000,
            "everyHit": 149864227,
            "moreItems": [
                2400000000,
                12150000000,
                38400000000
            ],
            "areas": [
                "Pirate Upper Deck"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(65, <SkillingNodeModel>{
            "id": "Spelunking5",
            "skill": "SPELUNKING",
            "name": "Kelp Forest",
            "defence": 500000000,
            "exp": 5000,
            "firstChance": 125000000,
            "everyHit": 4995474219,
            "moreItems": [
                80000000000,
                405000000000,
                1280000000000
            ],
            "areas": [
                "Where the Kelp Meets Trench"
            ],
            "nest": ""
        }),
        new SkillingNodeBase(66, <SkillingNodeModel>{
            "id": "Spelunking6",
            "skill": "SPELUNKING",
            "name": "Burned Tunnel",
            "defence": 100000000000,
            "exp": 10000,
            "firstChance": 25000000000,
            "everyHit": 999094843750,
            "moreItems": [
                16000000000000,
                81000000000000,
                256000000000000
            ],
            "areas": [
                "Molten Edge"
            ],
            "nest": ""
        })    
]
}
