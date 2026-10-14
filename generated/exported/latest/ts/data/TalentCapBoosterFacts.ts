import { TalentCapBoosterModel } from '../model/talentCapBoosterModel';

export class TalentCapBoosterBase { constructor(public index: number, public data: TalentCapBoosterModel) { } }



export const initTalentCapBoosterFacts = () => {
    return [    
        new TalentCapBoosterBase(0, <TalentCapBoosterModel>{
            "talent": 10,
            "base": 100,
            "boosters": [
                81,
                143,
                51
            ]
        }),
        new TalentCapBoosterBase(1, <TalentCapBoosterModel>{
            "talent": 11,
            "base": 100,
            "boosters": [
                293,
                368,
                52
            ]
        }),
        new TalentCapBoosterBase(2, <TalentCapBoosterModel>{
            "talent": 12,
            "base": 100,
            "boosters": [
                488,
                533,
                53
            ]
        }),
        new TalentCapBoosterBase(3, <TalentCapBoosterModel>{
            "talent": 75,
            "base": 100,
            "boosters": [
                38
            ]
        }),
        new TalentCapBoosterBase(4, <TalentCapBoosterModel>{
            "talent": 23,
            "base": 100,
            "boosters": [
                38,
                54
            ]
        }),
        new TalentCapBoosterBase(5, <TalentCapBoosterModel>{
            "talent": 87,
            "base": 100,
            "boosters": [
                114
            ]
        }),
        new TalentCapBoosterBase(6, <TalentCapBoosterModel>{
            "talent": 86,
            "base": 100,
            "boosters": [
                129
            ]
        }),
        new TalentCapBoosterBase(7, <TalentCapBoosterModel>{
            "talent": 266,
            "base": 100,
            "boosters": [
                294
            ]
        }),
        new TalentCapBoosterBase(8, <TalentCapBoosterModel>{
            "talent": 267,
            "base": 100,
            "boosters": [
                309
            ]
        }),
        new TalentCapBoosterBase(9, <TalentCapBoosterModel>{
            "talent": 446,
            "base": 100,
            "boosters": [
                474
            ]
        }),
        new TalentCapBoosterBase(10, <TalentCapBoosterModel>{
            "talent": 447,
            "base": 100,
            "boosters": [
                489
            ]
        }),
        new TalentCapBoosterBase(11, <TalentCapBoosterModel>{
            "talent": 79,
            "base": 100,
            "boosters": [
                39
            ]
        })    
]
}
