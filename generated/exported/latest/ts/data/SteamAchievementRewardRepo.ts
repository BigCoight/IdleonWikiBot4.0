import { SteamAchievementRewardModel } from '../model/steamAchievementRewardModel';

export class SteamAchievementRewardBase { constructor(public index: number, public data: SteamAchievementRewardModel) { } }



export const initSteamAchievementRewardRepo = () => {
    return [    
        new SteamAchievementRewardBase(0, <SteamAchievementRewardModel>{
            "index": 0,
            "requirement": 1,
            "gemDrops": 10,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(1, <SteamAchievementRewardModel>{
            "index": 1,
            "requirement": 1,
            "gemDrops": 18,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(2, <SteamAchievementRewardModel>{
            "index": 2,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(3, <SteamAchievementRewardModel>{
            "index": 3,
            "requirement": 20,
            "gemDrops": 8,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(4, <SteamAchievementRewardModel>{
            "index": 4,
            "requirement": 40,
            "gemDrops": 12,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(5, <SteamAchievementRewardModel>{
            "index": 5,
            "requirement": 60,
            "gemDrops": 16,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(6, <SteamAchievementRewardModel>{
            "index": 6,
            "requirement": 80,
            "gemDrops": 20,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(7, <SteamAchievementRewardModel>{
            "index": 7,
            "requirement": 100,
            "gemDrops": 23,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(8, <SteamAchievementRewardModel>{
            "index": 8,
            "requirement": 125,
            "gemDrops": 30,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(9, <SteamAchievementRewardModel>{
            "index": 9,
            "requirement": 1,
            "gemDrops": 8,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(10, <SteamAchievementRewardModel>{
            "index": 10,
            "requirement": 1,
            "gemDrops": 15,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(11, <SteamAchievementRewardModel>{
            "index": 11,
            "requirement": 1,
            "gemDrops": 20,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(12, <SteamAchievementRewardModel>{
            "index": 12,
            "requirement": 500,
            "gemDrops": 14,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(13, <SteamAchievementRewardModel>{
            "index": 13,
            "requirement": 3000,
            "gemDrops": 22,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(14, <SteamAchievementRewardModel>{
            "index": 14,
            "requirement": 2,
            "gemDrops": 8,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(15, <SteamAchievementRewardModel>{
            "index": 15,
            "requirement": 4,
            "gemDrops": 16,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(16, <SteamAchievementRewardModel>{
            "index": 16,
            "requirement": 8,
            "gemDrops": 25,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(17, <SteamAchievementRewardModel>{
            "index": 17,
            "requirement": 25,
            "gemDrops": 8,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(18, <SteamAchievementRewardModel>{
            "index": 18,
            "requirement": 75,
            "gemDrops": 16,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(19, <SteamAchievementRewardModel>{
            "index": 19,
            "requirement": 150,
            "gemDrops": 24,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(20, <SteamAchievementRewardModel>{
            "index": 20,
            "requirement": 10,
            "gemDrops": 8,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(21, <SteamAchievementRewardModel>{
            "index": 21,
            "requirement": 30,
            "gemDrops": 16,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(22, <SteamAchievementRewardModel>{
            "index": 22,
            "requirement": 100,
            "gemDrops": 24,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(23, <SteamAchievementRewardModel>{
            "index": 23,
            "requirement": 1,
            "gemDrops": 10,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(24, <SteamAchievementRewardModel>{
            "index": 24,
            "requirement": 1,
            "gemDrops": 20,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(25, <SteamAchievementRewardModel>{
            "index": 25,
            "requirement": 1,
            "gemDrops": 15,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(26, <SteamAchievementRewardModel>{
            "index": 26,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(27, <SteamAchievementRewardModel>{
            "index": 27,
            "requirement": 13,
            "gemDrops": 20,
            "timeCandyDrops": 1,
            "timeCandyTier": 3
        }),
        new SteamAchievementRewardBase(28, <SteamAchievementRewardModel>{
            "index": 28,
            "requirement": 1,
            "gemDrops": 15,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(29, <SteamAchievementRewardModel>{
            "index": 29,
            "requirement": 103,
            "gemDrops": 25,
            "timeCandyDrops": 2,
            "timeCandyTier": 3
        }),
        new SteamAchievementRewardBase(30, <SteamAchievementRewardModel>{
            "index": 30,
            "requirement": 141,
            "gemDrops": 25,
            "timeCandyDrops": 1,
            "timeCandyTier": 3
        }),
        new SteamAchievementRewardBase(31, <SteamAchievementRewardModel>{
            "index": 31,
            "requirement": 67,
            "gemDrops": 25,
            "timeCandyDrops": 2,
            "timeCandyTier": 3
        }),
        new SteamAchievementRewardBase(32, <SteamAchievementRewardModel>{
            "index": 32,
            "requirement": 128,
            "gemDrops": 25,
            "timeCandyDrops": 1,
            "timeCandyTier": 3
        }),
        new SteamAchievementRewardBase(33, <SteamAchievementRewardModel>{
            "index": 33,
            "requirement": 1,
            "gemDrops": 8,
            "timeCandyDrops": 2,
            "timeCandyTier": 1
        }),
        new SteamAchievementRewardBase(34, <SteamAchievementRewardModel>{
            "index": 34,
            "requirement": 100,
            "gemDrops": 20,
            "timeCandyDrops": 2,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(35, <SteamAchievementRewardModel>{
            "index": 35,
            "requirement": 2000,
            "gemDrops": 30,
            "timeCandyDrops": 1,
            "timeCandyTier": 4
        }),
        new SteamAchievementRewardBase(36, <SteamAchievementRewardModel>{
            "index": 36,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 2,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(37, <SteamAchievementRewardModel>{
            "index": 37,
            "requirement": 1,
            "gemDrops": 35,
            "timeCandyDrops": 2,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(38, <SteamAchievementRewardModel>{
            "index": 38,
            "requirement": 1,
            "gemDrops": 10,
            "timeCandyDrops": 1,
            "timeCandyTier": 1
        }),
        new SteamAchievementRewardBase(39, <SteamAchievementRewardModel>{
            "index": 39,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 2,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(40, <SteamAchievementRewardModel>{
            "index": 40,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 0,
            "timeCandyTier": 0
        }),
        new SteamAchievementRewardBase(41, <SteamAchievementRewardModel>{
            "index": 41,
            "requirement": 1,
            "gemDrops": 40,
            "timeCandyDrops": 4,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(42, <SteamAchievementRewardModel>{
            "index": 42,
            "requirement": 1,
            "gemDrops": 10,
            "timeCandyDrops": 1,
            "timeCandyTier": 1
        }),
        new SteamAchievementRewardBase(43, <SteamAchievementRewardModel>{
            "index": 43,
            "requirement": 1,
            "gemDrops": 15,
            "timeCandyDrops": 1,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(44, <SteamAchievementRewardModel>{
            "index": 44,
            "requirement": 1,
            "gemDrops": 20,
            "timeCandyDrops": 2,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(45, <SteamAchievementRewardModel>{
            "index": 45,
            "requirement": 1,
            "gemDrops": 18,
            "timeCandyDrops": 1,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(46, <SteamAchievementRewardModel>{
            "index": 46,
            "requirement": 100,
            "gemDrops": 5,
            "timeCandyDrops": 1,
            "timeCandyTier": 1
        }),
        new SteamAchievementRewardBase(47, <SteamAchievementRewardModel>{
            "index": 47,
            "requirement": 2000,
            "gemDrops": 12,
            "timeCandyDrops": 1,
            "timeCandyTier": 4
        }),
        new SteamAchievementRewardBase(48, <SteamAchievementRewardModel>{
            "index": 48,
            "requirement": 30000,
            "gemDrops": 25,
            "timeCandyDrops": 1,
            "timeCandyTier": 5
        }),
        new SteamAchievementRewardBase(49, <SteamAchievementRewardModel>{
            "index": 49,
            "requirement": 111000,
            "gemDrops": 100,
            "timeCandyDrops": 1,
            "timeCandyTier": 6
        }),
        new SteamAchievementRewardBase(50, <SteamAchievementRewardModel>{
            "index": 50,
            "requirement": 20000,
            "gemDrops": 50,
            "timeCandyDrops": 1,
            "timeCandyTier": 5
        }),
        new SteamAchievementRewardBase(51, <SteamAchievementRewardModel>{
            "index": 51,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 1,
            "timeCandyTier": 3
        }),
        new SteamAchievementRewardBase(52, <SteamAchievementRewardModel>{
            "index": 52,
            "requirement": 1,
            "gemDrops": 15,
            "timeCandyDrops": 2,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(53, <SteamAchievementRewardModel>{
            "index": 53,
            "requirement": 1,
            "gemDrops": 15,
            "timeCandyDrops": 3,
            "timeCandyTier": 2
        }),
        new SteamAchievementRewardBase(54, <SteamAchievementRewardModel>{
            "index": 54,
            "requirement": 1,
            "gemDrops": 25,
            "timeCandyDrops": 3,
            "timeCandyTier": 4
        }),
        new SteamAchievementRewardBase(55, <SteamAchievementRewardModel>{
            "index": 55,
            "requirement": 1,
            "gemDrops": 30,
            "timeCandyDrops": 5,
            "timeCandyTier": 6
        }),
        new SteamAchievementRewardBase(56, <SteamAchievementRewardModel>{
            "index": 56,
            "requirement": 1,
            "gemDrops": 1,
            "timeCandyDrops": 1,
            "timeCandyTier": 5
        }),
        new SteamAchievementRewardBase(57, <SteamAchievementRewardModel>{
            "index": 57,
            "requirement": 1,
            "gemDrops": 30,
            "timeCandyDrops": 1,
            "timeCandyTier": 5
        }),
        new SteamAchievementRewardBase(58, <SteamAchievementRewardModel>{
            "index": 58,
            "requirement": 1,
            "gemDrops": 30,
            "timeCandyDrops": 2,
            "timeCandyTier": 4
        }),
        new SteamAchievementRewardBase(59, <SteamAchievementRewardModel>{
            "index": 59,
            "requirement": 1000,
            "gemDrops": 50,
            "timeCandyDrops": 1,
            "timeCandyTier": 6
        }),
        new SteamAchievementRewardBase(60, <SteamAchievementRewardModel>{
            "index": 60,
            "requirement": 1,
            "gemDrops": 50,
            "timeCandyDrops": 5,
            "timeCandyTier": 4
        })    
]
}
