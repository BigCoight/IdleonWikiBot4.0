import { RiftTaskModel } from '../model/riftTaskModel';

export class RiftTaskBase { constructor(public index: number, public data: RiftTaskModel) { } }



export const initRiftTaskRepo = () => {
    return [    
        new RiftTaskBase(0, <RiftTaskModel>{
            "id": 0,
            "description": "DEFEAT 500 MONSTERS WITHIN 5 MIN. @ YOU'VE DEFEATED { SO FAR...",
            "requirement": 500,
            "levels": [
                0,
                3,
                12,
                23,
                31,
                60,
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
            "description": "KILL 200000 MONSTERS WHILE AFK. YOU'VE KILLED { SO FAR...",
            "requirement": 200000,
            "levels": [
                9,
                32
            ]
        }),
        new RiftTaskBase(2, <RiftTaskModel>{
            "id": 2,
            "description": "COLLECT 3 RIFT TEAR DROPS FROM MOBS WITHIN 60 MINUTES. YOU HAVE { SO FAR...",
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
            "description": "DEFEAT THE MEGA MONSTER, WHO CAN SELF HEAL, ON 4 CHARS. YOU'VE DONE { SO FAR...",
            "requirement": 4,
            "levels": [
                4,
                6,
                18,
                27,
                37,
                46,
                62
            ]
        }),
        new RiftTaskBase(4, <RiftTaskModel>{
            "id": 4,
            "description": "DEFEAT ALL MOBS BEFORE THEY RESPAWN ON 3 CHARACTERS. YOU'VE DONE { SO FAR...",
            "requirement": 3,
            "levels": [
                2,
                13,
                20,
                33,
                40
            ]
        }),
        new RiftTaskBase(5, <RiftTaskModel>{
            "id": 5,
            "description": "KILL A LAVA SKULL MONSTER ON 2 CHARS. SKULLS SPREAD HALF THE TIME. YOU HAVE { SO FAR...",
            "requirement": 2,
            "levels": []
        }),
        new RiftTaskBase(6, <RiftTaskModel>{
            "id": 6,
            "description": "GET AN ORB SCORE OF 180 ON YOUR DIVINE KNIGHT. YOUR BEST IS { SO FAR...",
            "requirement": 180,
            "levels": [
                7,
                17,
                28,
                42
            ]
        }),
        new RiftTaskBase(7, <RiftTaskModel>{
            "id": 7,
            "description": "GET A PIRATE FLAG SCORE OF 75 ON YOUR SIEGE BREAKER. YOUR BEST IS { SO FAR...",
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
            "description": "GET A WORMHOLE SCORE OF 60 ON YOUR ELEMENTAL SORCERER. YOUR BEST IS { SO FAR...",
            "requirement": 60,
            "levels": [
                8,
                26,
                43
            ]
        }),
        new RiftTaskBase(9, <RiftTaskModel>{
            "id": 9,
            "description": "YOU CANNOT PROGRESS FURTHER. BUT THERE WILL BE MORE...",
            "requirement": 1,
            "levels": [
                65,
                66,
                67,
                68,
                69,
                70,
                71,
                72,
                73,
                74
            ]
        }),
        new RiftTaskBase(10, <RiftTaskModel>{
            "id": 10,
            "description": "KILL 1000000 MONSTERS WHILE AFK. YOU'VE KILLED { SO FAR...",
            "requirement": 1000000,
            "levels": [
                14,
                19,
                45
            ]
        }),
        new RiftTaskBase(11, <RiftTaskModel>{
            "id": 11,
            "description": "KILL 5000000 MONSTERS WHILE AFK. YOU'VE KILLED { SO FAR...",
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
            "description": "GET 5000 SKULL POINTS. BETTER SKULLS ARE WORTH MORE. YOU HAVE { SO FAR...",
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
            "description": "GET 1000 SKULL POINTS. BETTER SKULLS ARE WORTH MORE. YOU HAVE { SO FAR...",
            "requirement": 1000,
            "levels": [
                5,
                30
            ]
        }),
        new RiftTaskBase(14, <RiftTaskModel>{
            "id": 14,
            "description": "DEFEAT ANY MONSTER HERE ON 11 CHARS. YOU'VE DONE { SO FAR...",
            "requirement": 11,
            "levels": [
                59,
                63
            ]
        }),
        new RiftTaskBase(15, <RiftTaskModel>{
            "id": 15,
            "description": "DEFEAT ANY MONSTER HERE ON 12 CHARS. YOU'VE DONE { SO FAR...",
            "requirement": 12,
            "levels": []
        })    
]
}
