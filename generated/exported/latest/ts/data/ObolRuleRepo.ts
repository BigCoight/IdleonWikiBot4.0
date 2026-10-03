import { ObolRuleModel } from '../model/obolRuleModel';

export class ObolRuleBase { constructor(public index: number, public data: ObolRuleModel) { } }



export const initObolRuleRepo = () => {
    return [    
        new ObolRuleBase(0, <ObolRuleModel>{
            "item": "ObolHyper0",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(1, <ObolRuleModel>{
            "item": "ObolHyper1",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(2, <ObolRuleModel>{
            "item": "ObolHyper2",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(3, <ObolRuleModel>{
            "item": "ObolHyper3",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(4, <ObolRuleModel>{
            "item": "ObolHyperB0",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(5, <ObolRuleModel>{
            "item": "ObolHyperB1",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(6, <ObolRuleModel>{
            "item": "ObolHyperB2",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(7, <ObolRuleModel>{
            "item": "ObolHyperB3",
            "tier": 5,
            "combineChance": 0.1111111111111111,
            "lossChance": 0,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(8, <ObolRuleModel>{
            "item": "ObolBronze0",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(9, <ObolRuleModel>{
            "item": "ObolSilver0",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(10, <ObolRuleModel>{
            "item": "ObolGold0",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(11, <ObolRuleModel>{
            "item": "ObolPlatinum0",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(12, <ObolRuleModel>{
            "item": "ObolPink0",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(13, <ObolRuleModel>{
            "item": "ObolBronze1",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(14, <ObolRuleModel>{
            "item": "ObolSilver1",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(15, <ObolRuleModel>{
            "item": "ObolGold1",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(16, <ObolRuleModel>{
            "item": "ObolPlatinum1",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(17, <ObolRuleModel>{
            "item": "ObolPink1",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(18, <ObolRuleModel>{
            "item": "ObolBronze2",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(19, <ObolRuleModel>{
            "item": "ObolSilver2",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(20, <ObolRuleModel>{
            "item": "ObolGold2",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(21, <ObolRuleModel>{
            "item": "ObolPlatinum2",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(22, <ObolRuleModel>{
            "item": "ObolPink2",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(23, <ObolRuleModel>{
            "item": "ObolBronze3",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(24, <ObolRuleModel>{
            "item": "ObolSilver3",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(25, <ObolRuleModel>{
            "item": "ObolGold3",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(26, <ObolRuleModel>{
            "item": "ObolPlatinum3",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(27, <ObolRuleModel>{
            "item": "ObolPink3",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(28, <ObolRuleModel>{
            "item": "ObolBronzeDamage",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(29, <ObolRuleModel>{
            "item": "ObolSilverDamage",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(30, <ObolRuleModel>{
            "item": "ObolGoldDamage",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(31, <ObolRuleModel>{
            "item": "ObolPlatinumDamage",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(32, <ObolRuleModel>{
            "item": "ObolPinkDamage",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(33, <ObolRuleModel>{
            "item": "ObolPlatinumSpeed",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(34, <ObolRuleModel>{
            "item": "ObolSilverMoney",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(35, <ObolRuleModel>{
            "item": "ObolGoldMoney",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(36, <ObolRuleModel>{
            "item": "ObolBronzeMining",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(37, <ObolRuleModel>{
            "item": "ObolSilverMining",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(38, <ObolRuleModel>{
            "item": "ObolGoldMining",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(39, <ObolRuleModel>{
            "item": "ObolPlatinumMining",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(40, <ObolRuleModel>{
            "item": "ObolPinkMining",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(41, <ObolRuleModel>{
            "item": "ObolBronzeChoppin",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(42, <ObolRuleModel>{
            "item": "ObolSilverChoppin",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(43, <ObolRuleModel>{
            "item": "ObolGoldChoppin",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(44, <ObolRuleModel>{
            "item": "ObolPlatinumChoppin",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(45, <ObolRuleModel>{
            "item": "ObolPinkChoppin",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(46, <ObolRuleModel>{
            "item": "ObolBronzeFishing",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(47, <ObolRuleModel>{
            "item": "ObolSilverFishing",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(48, <ObolRuleModel>{
            "item": "ObolGoldFishing",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(49, <ObolRuleModel>{
            "item": "ObolPlatinumFishing",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(50, <ObolRuleModel>{
            "item": "ObolPinkFishing",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(51, <ObolRuleModel>{
            "item": "ObolBronzeCatching",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(52, <ObolRuleModel>{
            "item": "ObolSilverCatching",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(53, <ObolRuleModel>{
            "item": "ObolGoldCatching",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(54, <ObolRuleModel>{
            "item": "ObolPlatinumCatching",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(55, <ObolRuleModel>{
            "item": "ObolPinkCatching",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(56, <ObolRuleModel>{
            "item": "ObolSilverLuck",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(57, <ObolRuleModel>{
            "item": "ObolGoldLuck",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(58, <ObolRuleModel>{
            "item": "ObolPlatinumLuck",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(59, <ObolRuleModel>{
            "item": "ObolPinkLuck",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(60, <ObolRuleModel>{
            "item": "ObolBronzePop",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(61, <ObolRuleModel>{
            "item": "ObolSilverPop",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(62, <ObolRuleModel>{
            "item": "ObolGoldPop",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(63, <ObolRuleModel>{
            "item": "ObolPlatinumPop",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(64, <ObolRuleModel>{
            "item": "ObolPinkPop",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(65, <ObolRuleModel>{
            "item": "ObolBronzeKill",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(66, <ObolRuleModel>{
            "item": "ObolSilverKill",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(67, <ObolRuleModel>{
            "item": "ObolGoldKill",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(68, <ObolRuleModel>{
            "item": "ObolPlatinumKill",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(69, <ObolRuleModel>{
            "item": "ObolPinkKill",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(70, <ObolRuleModel>{
            "item": "ObolBronzeEXP",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(71, <ObolRuleModel>{
            "item": "ObolSilverEXP",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(72, <ObolRuleModel>{
            "item": "ObolGoldEXP",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(73, <ObolRuleModel>{
            "item": "ObolPlatinumEXP",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(74, <ObolRuleModel>{
            "item": "ObolPinkEXP",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(75, <ObolRuleModel>{
            "item": "ObolBronzeCard",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(76, <ObolRuleModel>{
            "item": "ObolSilverCard",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(77, <ObolRuleModel>{
            "item": "ObolGoldCard",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(78, <ObolRuleModel>{
            "item": "ObolPlatinumCard",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(79, <ObolRuleModel>{
            "item": "ObolPinkCard",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(80, <ObolRuleModel>{
            "item": "ObolBronzeDef",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(81, <ObolRuleModel>{
            "item": "ObolSilverDef",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(82, <ObolRuleModel>{
            "item": "ObolGoldDef",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(83, <ObolRuleModel>{
            "item": "ObolPlatinumDef",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(84, <ObolRuleModel>{
            "item": "ObolPinkDef",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(85, <ObolRuleModel>{
            "item": "ObolBronzeTrapping",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(86, <ObolRuleModel>{
            "item": "ObolSilverTrapping",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(87, <ObolRuleModel>{
            "item": "ObolGoldTrapping",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(88, <ObolRuleModel>{
            "item": "ObolPlatinumTrapping",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(89, <ObolRuleModel>{
            "item": "ObolPinkTrapping",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(90, <ObolRuleModel>{
            "item": "ObolBronzeCons",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(91, <ObolRuleModel>{
            "item": "ObolSilverCons",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(92, <ObolRuleModel>{
            "item": "ObolGoldCons",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(93, <ObolRuleModel>{
            "item": "ObolPlatinumCons",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(94, <ObolRuleModel>{
            "item": "ObolPinkCons",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(95, <ObolRuleModel>{
            "item": "ObolBronzeWorship",
            "tier": 0,
            "combineChance": 0.25,
            "lossChance": 0.1,
            "fragmentCost": 1,
            "coinCost": 707,
            "fragments": 1,
            "fragmentsWithAchievement": 1
        }),
        new ObolRuleBase(96, <ObolRuleModel>{
            "item": "ObolSilverWorship",
            "tier": 1,
            "combineChance": 0.2,
            "lossChance": 0.05,
            "fragmentCost": 3,
            "coinCost": 8375,
            "fragments": 3,
            "fragmentsWithAchievement": 3
        }),
        new ObolRuleBase(97, <ObolRuleModel>{
            "item": "ObolGoldWorship",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 7,
            "coinCost": 76109,
            "fragments": 8,
            "fragmentsWithAchievement": 9
        }),
        new ObolRuleBase(98, <ObolRuleModel>{
            "item": "ObolPlatinumWorship",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(99, <ObolRuleModel>{
            "item": "ObolPinkWorship",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(100, <ObolRuleModel>{
            "item": "ObolAmarokA",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(101, <ObolRuleModel>{
            "item": "ObolEfauntA",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(102, <ObolRuleModel>{
            "item": "ObolChizoarA",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(103, <ObolRuleModel>{
            "item": "ObolSlush",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(104, <ObolRuleModel>{
            "item": "ObolLava",
            "tier": 3,
            "combineChance": 0.14285714285714285,
            "lossChance": 0,
            "fragmentCost": 16,
            "coinCost": 598140,
            "fragments": 20,
            "fragmentsWithAchievement": 24
        }),
        new ObolRuleBase(105, <ObolRuleModel>{
            "item": "ObolTroll",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(106, <ObolRuleModel>{
            "item": "ObolFrog",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(107, <ObolRuleModel>{
            "item": "ObolKnight",
            "tier": 2,
            "combineChance": 0.16666666666666666,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(108, <ObolRuleModel>{
            "item": "ObolKruk",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        }),
        new ObolRuleBase(109, <ObolRuleModel>{
            "item": "ObolEmp",
            "tier": 4,
            "combineChance": 0.125,
            "lossChance": 0,
            "fragmentCost": 40,
            "coinCost": 4700754,
            "fragments": 50,
            "fragmentsWithAchievement": 60
        })    
]
}
