import { JellyRulesModel } from '../model/jellyRulesModel';

export class JellyRulesBase { constructor(public index: number, public data: JellyRulesModel) { } }



export const initJellyRulesFacts = () => {
    return [    
        new JellyRulesBase(0, <JellyRulesModel>{
            "researchBase": 15,
            "researchStep": 2,
            "researchEvery": 15,
            "researchLessEvery": 11,
            "costFloor": 0.1,
            "costPositionDivisor": 7,
            "costConstant": 6,
            "costLinear": 5,
            "costGrowthBase": 1.4,
            "costGrowthAfter": 3,
            "costGrowthDivisor": 30,
            "costGrowthFrom": 4,
            "costLateGrowth": 1.3,
            "costLateFrom": 20,
            "discountUpgrade": 34,
            "expBase": 20,
            "expGrowth": 1.3,
            "hpListed": [
                100,
                200,
                400,
                1000,
                2000,
                4000,
                6000,
                10000,
                15000,
                30000,
                50000,
                100000
            ],
            "hpBase": 100000,
            "hpGrowth": 1.65,
            "hpAfter": 11,
            "hpTierStep": 0.9,
            "hpTierAfter": 11,
            "hpTierEvery": 12,
            "timeBase": 30,
            "timeStep": 5,
            "timeEvery": 12,
            "attackLeast": 10,
            "attackBase": 120,
            "attackStep": 20,
            "attackEvery": 6,
            "attackStepped": false,
            "cooldownScale": 1.5,
            "cooldowns": [
                145,
                60,
                400,
                160,
                750,
                200,
                10,
                20,
                30
            ],
            "damageScale": 5,
            "damages": [
                1,
                1.2,
                12,
                6,
                20,
                1,
                2,
                4,
                1
            ],
            "levelDamageUpgrade": 17,
            "levelDamageDivisor": 100,
            "cellsMost": 8,
            "cultivationUpgrades": [
                0,
                1,
                2,
                3,
                4,
                5,
                6,
                7
            ],
            "feverUpgrade": 16,
            "organelleSpeed": 1.5,
            "virusesBase": 1,
            "virusesUpgrade": 15,
            "steroidBase": 50,
            "steroidUpgrade": 29
        })    
]
}
