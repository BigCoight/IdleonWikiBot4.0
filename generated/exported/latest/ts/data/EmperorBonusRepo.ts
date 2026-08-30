import { EmperorBonusModel } from '../model/emperorBonusModel';

export class EmperorBonusBase { constructor(public index: number, public data: EmperorBonusModel) { } }



export const initEmperorBonusRepo = () => {
    return [    
        new EmperorBonusBase(0, <EmperorBonusModel>{
            "id": 0,
            "bonus": "}x Ninja Stealth",
            "value": 30,
            "awardedAt": [
                0,
                2,
                6,
                11,
                15,
                19,
                25,
                32,
                44
            ]
        }),
        new EmperorBonusBase(1, <EmperorBonusModel>{
            "id": 1,
            "bonus": "}x Deathbringer Extra Bones",
            "value": 5,
            "awardedAt": [
                1,
                4,
                10,
                16,
                26,
                37,
                47
            ]
        }),
        new EmperorBonusBase(2, <EmperorBonusModel>{
            "id": 2,
            "bonus": "$% cheaper Farming Upgrades",
            "value": 20,
            "awardedAt": [
                3,
                7,
                12,
                17,
                23,
                36,
                45
            ]
        }),
        new EmperorBonusBase(3, <EmperorBonusModel>{
            "id": 3,
            "bonus": "+{ Opals",
            "value": 1,
            "awardedAt": [
                9,
                27
            ]
        }),
        new EmperorBonusBase(4, <EmperorBonusModel>{
            "id": 4,
            "bonus": "}x Windwalker Extra Dust",
            "value": 5,
            "awardedAt": [
                5,
                8,
                13,
                18,
                22,
                29,
                40
            ]
        }),
        new EmperorBonusBase(5, <EmperorBonusModel>{
            "id": 5,
            "bonus": "+{% Equinox Bar Fill Rate",
            "value": 15,
            "awardedAt": [
                14,
                21,
                28,
                41
            ]
        }),
        new EmperorBonusBase(6, <EmperorBonusModel>{
            "id": 6,
            "bonus": "}x Arcane Cultist Extra Tachyons",
            "value": 5,
            "awardedAt": [
                20,
                34,
                43
            ]
        }),
        new EmperorBonusBase(7, <EmperorBonusModel>{
            "id": 7,
            "bonus": "}x Gaming Bit gain",
            "value": 50,
            "awardedAt": [
                24,
                33,
                38,
                42
            ]
        }),
        new EmperorBonusBase(8, <EmperorBonusModel>{
            "id": 8,
            "bonus": "}x Summoning Winner Bonuses",
            "value": 1,
            "awardedAt": [
                31
            ]
        }),
        new EmperorBonusBase(9, <EmperorBonusModel>{
            "id": 9,
            "bonus": "+{% something World 7ish",
            "value": 5,
            "awardedAt": [
                35
            ]
        }),
        new EmperorBonusBase(10, <EmperorBonusModel>{
            "id": 10,
            "bonus": "+{% something World 7ish",
            "value": 5,
            "awardedAt": [
                39
            ]
        }),
        new EmperorBonusBase(11, <EmperorBonusModel>{
            "id": 11,
            "bonus": "+{% Drop Rate",
            "value": 10,
            "awardedAt": [
                30,
                46
            ]
        })    
]
}
