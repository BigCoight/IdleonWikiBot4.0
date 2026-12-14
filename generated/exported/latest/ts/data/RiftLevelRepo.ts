import { RiftLevelModel } from '../model/riftLevelModel';

export class RiftLevelBase { constructor(public index: number, public data: RiftLevelModel) { } }



export const initRiftLevelRepo = () => {
    return [    
        new RiftLevelBase(0, <RiftLevelModel>{
            "level": 1,
            "monster": "slimeG",
            "health": 5000000,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(1, <RiftLevelModel>{
            "level": 2,
            "monster": "frogG",
            "health": 5560000.000000001,
            "task": "COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_60_MINUTES._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(2, <RiftLevelModel>{
            "level": 3,
            "monster": "crabcakeB",
            "health": 6204980.000000001,
            "task": "DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(3, <RiftLevelModel>{
            "level": 4,
            "monster": "potato",
            "health": 6949644.480000002,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(4, <RiftLevelModel>{
            "level": 5,
            "monster": "rift1",
            "health": 7811550.028880003,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(5, <RiftLevelModel>{
            "level": 6,
            "monster": "bloque",
            "health": 8811708.416000003,
            "task": "GET_1000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(6, <RiftLevelModel>{
            "level": 7,
            "monster": "glass",
            "health": 9975327.10816876,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(7, <RiftLevelModel>{
            "level": 8,
            "monster": "snakeG",
            "health": 11332720.633476583,
            "task": "GET_AN_ORB_SCORE_OF_180_ON_YOUR_DIVINE_KNIGHT._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(8, <RiftLevelModel>{
            "level": 9,
            "monster": "w4b2",
            "health": 12920434.788825355,
            "task": "GET_A_WORMHOLE_SCORE_OF_60_ON_YOUR_ELEMENTAL_SORCERER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(9, <RiftLevelModel>{
            "level": 10,
            "monster": "rift2",
            "health": 14782636.611686725,
            "task": "KILL_200000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(10, <RiftLevelModel>{
            "level": 11,
            "monster": "mamoth",
            "health": 16972836.94961113,
            "task": "COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_60_MINUTES._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(11, <RiftLevelModel>{
            "level": 12,
            "monster": "w5a1",
            "health": 19939469.727906752,
            "task": "GET_5000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(12, <RiftLevelModel>{
            "level": 13,
            "monster": "sandcastle",
            "health": 23587241.25100469,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(13, <RiftLevelModel>{
            "level": 14,
            "monster": "frogBIG",
            "health": 28095020.619197227,
            "task": "DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(14, <RiftLevelModel>{
            "level": 15,
            "monster": "rift1",
            "health": 33694161.346321,
            "task": "KILL_1000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(15, <RiftLevelModel>{
            "level": 16,
            "monster": "jarSand",
            "health": 40685308.14581172,
            "task": "GET_A_PIRATE_FLAG_SCORE_OF_75_ON_YOUR_SIEGE_BREAKER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(16, <RiftLevelModel>{
            "level": 17,
            "monster": "flake",
            "health": 49461006.01255254,
            "task": "GET_5000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(17, <RiftLevelModel>{
            "level": 18,
            "monster": "w4c2",
            "health": 60536249.92978099,
            "task": "GET_AN_ORB_SCORE_OF_180_ON_YOUR_DIVINE_KNIGHT._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(18, <RiftLevelModel>{
            "level": 19,
            "monster": "eye",
            "health": 74589948.84634334,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(19, <RiftLevelModel>{
            "level": 20,
            "monster": "rift3",
            "health": 92521456.80442667,
            "task": "KILL_1000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(20, <RiftLevelModel>{
            "level": 21,
            "monster": "w5b1",
            "health": 115527995.81824854,
            "task": "DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(21, <RiftLevelModel>{
            "level": 22,
            "monster": "sheepB",
            "health": 166953304.26178175,
            "task": "GET_A_PIRATE_FLAG_SCORE_OF_75_ON_YOUR_SIEGE_BREAKER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(22, <RiftLevelModel>{
            "level": 23,
            "monster": "moonman",
            "health": 245630027.90127695,
            "task": "GET_5000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(23, <RiftLevelModel>{
            "level": 24,
            "monster": "carrotO",
            "health": 367820398.5938999,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(24, <RiftLevelModel>{
            "level": 25,
            "monster": "rift2",
            "health": 560467147.1911659,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(25, <RiftLevelModel>{
            "level": 26,
            "monster": "w4c1",
            "health": 868799007.5383245,
            "task": "COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_60_MINUTES._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(26, <RiftLevelModel>{
            "level": 27,
            "monster": "beanG",
            "health": 1369748125.4859018,
            "task": "GET_A_WORMHOLE_SCORE_OF_60_ON_YOUR_ELEMENTAL_SORCERER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(27, <RiftLevelModel>{
            "level": 28,
            "monster": "snowball",
            "health": 2195908963.365249,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(28, <RiftLevelModel>{
            "level": 29,
            "monster": "sandgiant",
            "health": 3578842530.350407,
            "task": "GET_AN_ORB_SCORE_OF_180_ON_YOUR_DIVINE_KNIGHT._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(29, <RiftLevelModel>{
            "level": 30,
            "monster": "rift4",
            "health": 5928301434.779775,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(30, <RiftLevelModel>{
            "level": 31,
            "monster": "mushG",
            "health": 9978941306.084757,
            "task": "GET_1000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(31, <RiftLevelModel>{
            "level": 32,
            "monster": "snakeB",
            "health": 15510590955.429903,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(32, <RiftLevelModel>{
            "level": 33,
            "monster": "ram",
            "health": 24373963479.664547,
            "task": "KILL_200000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(33, <RiftLevelModel>{
            "level": 34,
            "monster": "w4b3",
            "health": 38720116161.09003,
            "task": "DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(34, <RiftLevelModel>{
            "level": 35,
            "monster": "rift1",
            "health": 62175491020.21317,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(35, <RiftLevelModel>{
            "level": 36,
            "monster": "coconut",
            "health": 100909927505.55731,
            "task": "GET_A_PIRATE_FLAG_SCORE_OF_75_ON_YOUR_SIEGE_BREAKER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(36, <RiftLevelModel>{
            "level": 37,
            "monster": "w5a4",
            "health": 165516502080.22507,
            "task": "COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_60_MINUTES._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(37, <RiftLevelModel>{
            "level": 38,
            "monster": "w4b1",
            "health": 274348556098.81378,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(38, <RiftLevelModel>{
            "level": 39,
            "monster": "w5b5",
            "health": 459494015390.0627,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(39, <RiftLevelModel>{
            "level": 40,
            "monster": "rift3",
            "health": 777562388539.8655,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(40, <RiftLevelModel>{
            "level": 41,
            "monster": "ghost",
            "health": 1329326934272.277,
            "task": "DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(41, <RiftLevelModel>{
            "level": 42,
            "monster": "potatoB",
            "health": 2295794742748.022,
            "task": "GET_5000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(42, <RiftLevelModel>{
            "level": 43,
            "monster": "penguin",
            "health": 4005005012977.93,
            "task": "GET_AN_ORB_SCORE_OF_180_ON_YOUR_DIVINE_KNIGHT._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(43, <RiftLevelModel>{
            "level": 44,
            "monster": "w5c2",
            "health": 7056777352219.238,
            "task": "GET_A_WORMHOLE_SCORE_OF_60_ON_YOUR_ELEMENTAL_SORCERER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(44, <RiftLevelModel>{
            "level": 45,
            "monster": "rift5",
            "health": 9808920519584.74,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(45, <RiftLevelModel>{
            "level": 46,
            "monster": "w5b4",
            "health": 13634399522222.791,
            "task": "KILL_1000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(46, <RiftLevelModel>{
            "level": 47,
            "monster": "w5a5",
            "health": 18951815335889.684,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(47, <RiftLevelModel>{
            "level": 48,
            "monster": "w4b4",
            "health": 26343023316886.656,
            "task": "COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_60_MINUTES._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(48, <RiftLevelModel>{
            "level": 49,
            "monster": "w4c4",
            "health": 36616802410472.46,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(49, <RiftLevelModel>{
            "level": 50,
            "monster": "rift4",
            "health": 50897355350556.73,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(50, <RiftLevelModel>{
            "level": 51,
            "monster": "w6a1",
            "health": 70747323937273.86,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(51, <RiftLevelModel>{
            "level": 52,
            "monster": "w5a2",
            "health": 98338780272810.66,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(52, <RiftLevelModel>{
            "level": 53,
            "monster": "ratB",
            "health": 136690904579206.83,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(53, <RiftLevelModel>{
            "level": 54,
            "monster": "frogG",
            "health": 190000357365097.5,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(54, <RiftLevelModel>{
            "level": 55,
            "monster": "rift2",
            "health": 264100496737485.56,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(55, <RiftLevelModel>{
            "level": 56,
            "monster": "w4a3",
            "health": 367099690465104.94,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(56, <RiftLevelModel>{
            "level": 57,
            "monster": "w6a4",
            "health": 510268569746496,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(57, <RiftLevelModel>{
            "level": 58,
            "monster": "w6a2",
            "health": 709273311947629.5,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(58, <RiftLevelModel>{
            "level": 59,
            "monster": "w4c3",
            "health": 985889903607205,
            "task": "KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."
        }),
        new RiftLevelBase(59, <RiftLevelModel>{
            "level": 60,
            "monster": "rift1",
            "health": 1370386966014015,
            "task": "DEFEAT_ANY_MONSTER_HERE_ON_11_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(60, <RiftLevelModel>{
            "level": 61,
            "monster": "w6a3",
            "health": 1904837882759481.2,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(61, <RiftLevelModel>{
            "level": 62,
            "monster": "w5b2",
            "health": 2647724657035679,
            "task": "GET_5000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."
        }),
        new RiftLevelBase(62, <RiftLevelModel>{
            "level": 63,
            "monster": "w6b2",
            "health": 3680337273279594,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(63, <RiftLevelModel>{
            "level": 64,
            "monster": "w6b3",
            "health": 5115668809858637,
            "task": "DEFEAT_ANY_MONSTER_HERE_ON_11_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(64, <RiftLevelModel>{
            "level": 65,
            "monster": "rift3",
            "health": 7110779645703505,
            "task": "GET_A_PIRATE_FLAG_SCORE_OF_75_ON_YOUR_SIEGE_BREAKER._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(65, <RiftLevelModel>{
            "level": 66,
            "monster": "w6b4",
            "health": 4.447792668387543e+19,
            "task": "DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."
        }),
        new RiftLevelBase(66, <RiftLevelModel>{
            "level": 67,
            "monster": "w6c1",
            "health": 2.7820943140764084e+20,
            "task": "DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(67, <RiftLevelModel>{
            "level": 68,
            "monster": "w6c2",
            "health": 1.7401999934547936e+21,
            "task": "DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(68, <RiftLevelModel>{
            "level": 69,
            "monster": "w6d3",
            "health": 1.0884950959059735e+22,
            "task": "GET_AN_ORB_SCORE_OF_180_ON_YOUR_DIVINE_KNIGHT._YOUR_BEST_IS_{_SO_FAR..."
        }),
        new RiftLevelBase(69, <RiftLevelModel>{
            "level": 70,
            "monster": "rift5",
            "health": 6.808536824891865e+22,
            "task": "DEFEAT_ANY_MONSTER_HERE_ON_11_CHARS._YOU'VE_DONE_{_SO_FAR..."
        }),
        new RiftLevelBase(70, <RiftLevelModel>{
            "level": 71,
            "monster": "slimeG",
            "health": 4.258739783969862e+23,
            "task": "YOU_CANNOT_PROGRESS_FURTHER._BUT_THERE_WILL_BE_MORE..."
        })    
]
}
