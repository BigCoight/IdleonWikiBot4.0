import { GameText } from '../model/gameText';
import { RiftTaskModel } from '../model/riftTaskModel';

export class RiftTaskBase { constructor(public index: number, public data: RiftTaskModel) { } }



export const initRiftTaskRepo = () => {
    return [    
        new RiftTaskBase(0, <RiftTaskModel>{
            "id": 0,
            "description": new GameText("DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU'VE_DEFEATED_{_SO_FAR..."),
            "requirement": 500,
            "levels": [
                0,
                3,
                12,
                23,
                31,
                60,
                65,
                75,
                76,
                77,
                78,
                79,
                80,
                81,
                82,
                83,
                84,
                85,
                86,
                87,
                88,
                89,
                90,
                91,
                92,
                93,
                94,
                95,
                96,
                97,
                98,
                99
            ]
        }),
        new RiftTaskBase(1, <RiftTaskModel>{
            "id": 1,
            "description": new GameText("KILL_200000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."),
            "requirement": 200000,
            "levels": [
                9,
                32
            ]
        }),
        new RiftTaskBase(2, <RiftTaskModel>{
            "id": 2,
            "description": new GameText("COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WITHIN_60_MINUTES._YOU_HAVE_{_SO_FAR..."),
            "requirement": 3,
            "levels": [
                1,
                10,
                25,
                36,
                47
            ]
        }),
        new RiftTaskBase(3, <RiftTaskModel>{
            "id": 3,
            "description": new GameText("DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_HEAL,_ON_4_CHARS._YOU'VE_DONE_{_SO_FAR..."),
            "requirement": 4,
            "levels": [
                4,
                6,
                18,
                27,
                37,
                46,
                62,
                67
            ]
        }),
        new RiftTaskBase(4, <RiftTaskModel>{
            "id": 4,
            "description": new GameText("DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_3_CHARACTERS._YOU'VE_DONE_{_SO_FAR..."),
            "requirement": 3,
            "levels": [
                2,
                13,
                20,
                33,
                40,
                66
            ]
        }),
        new RiftTaskBase(5, <RiftTaskModel>{
            "id": 5,
            "description": new GameText("KILL_A_LAVA_SKULL_MONSTER_ON_2_CHARS._SKULLS_SPREAD_HALF_THE_TIME._YOU_HAVE_{_SO_FAR..."),
            "requirement": 2,
            "levels": []
        }),
        new RiftTaskBase(6, <RiftTaskModel>{
            "id": 6,
            "description": new GameText("GET_AN_ORB_SCORE_OF_180_ON_YOUR_DIVINE_KNIGHT._YOUR_BEST_IS_{_SO_FAR..."),
            "requirement": 180,
            "levels": [
                7,
                17,
                28,
                42,
                68
            ]
        }),
        new RiftTaskBase(7, <RiftTaskModel>{
            "id": 7,
            "description": new GameText("GET_A_PIRATE_FLAG_SCORE_OF_75_ON_YOUR_SIEGE_BREAKER._YOUR_BEST_IS_{_SO_FAR..."),
            "requirement": 75,
            "levels": [
                15,
                21,
                35,
                64
            ]
        }),
        new RiftTaskBase(8, <RiftTaskModel>{
            "id": 8,
            "description": new GameText("GET_A_WORMHOLE_SCORE_OF_60_ON_YOUR_ELEMENTAL_SORCERER._YOUR_BEST_IS_{_SO_FAR..."),
            "requirement": 60,
            "levels": [
                8,
                26,
                43
            ]
        }),
        new RiftTaskBase(9, <RiftTaskModel>{
            "id": 9,
            "description": new GameText("YOU_CANNOT_PROGRESS_FURTHER._BUT_THERE_WILL_BE_MORE..."),
            "requirement": 1,
            "levels": [
                70,
                71,
                72,
                73,
                74
            ]
        }),
        new RiftTaskBase(10, <RiftTaskModel>{
            "id": 10,
            "description": new GameText("KILL_1000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."),
            "requirement": 1000000,
            "levels": [
                14,
                19,
                45
            ]
        }),
        new RiftTaskBase(11, <RiftTaskModel>{
            "id": 11,
            "description": new GameText("KILL_5000000_MONSTERS_WHILE_AFK._YOU'VE_KILLED_{_SO_FAR..."),
            "requirement": 5000000,
            "levels": [
                24,
                29,
                34,
                38,
                39,
                44,
                48,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                56,
                57,
                58
            ]
        }),
        new RiftTaskBase(12, <RiftTaskModel>{
            "id": 12,
            "description": new GameText("GET_5000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."),
            "requirement": 5000,
            "levels": [
                11,
                16,
                22,
                41,
                61
            ]
        }),
        new RiftTaskBase(13, <RiftTaskModel>{
            "id": 13,
            "description": new GameText("GET_1000_SKULL_POINTS._BETTER_SKULLS_ARE_WORTH_MORE._YOU_HAVE_{_SO_FAR..."),
            "requirement": 1000,
            "levels": [
                5,
                30
            ]
        }),
        new RiftTaskBase(14, <RiftTaskModel>{
            "id": 14,
            "description": new GameText("DEFEAT_ANY_MONSTER_HERE_ON_11_CHARS._YOU'VE_DONE_{_SO_FAR..."),
            "requirement": 11,
            "levels": [
                59,
                63,
                69
            ]
        }),
        new RiftTaskBase(15, <RiftTaskModel>{
            "id": 15,
            "description": new GameText("DEFEAT_ANY_MONSTER_HERE_ON_12_CHARS._YOU'VE_DONE_{_SO_FAR..."),
            "requirement": 12,
            "levels": []
        })    
]
}
