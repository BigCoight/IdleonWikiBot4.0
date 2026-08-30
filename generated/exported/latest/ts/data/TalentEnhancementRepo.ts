import { TalentEnhancementModel } from '../model/talentEnhancementModel';

export class TalentEnhancementBase { constructor(public index: number, public data: TalentEnhancementModel) { } }



export const initTalentEnhancementRepo = () => {
    return [    
        new TalentEnhancementBase(0, <TalentEnhancementModel>{
            "talent": 35,
            "description": "Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }%"
        }),
        new TalentEnhancementBase(1, <TalentEnhancementModel>{
            "talent": 42,
            "description": "Left Hand of Learning also applies for you, and gives double its bonus to you specifically."
        }),
        new TalentEnhancementBase(2, <TalentEnhancementModel>{
            "talent": 43,
            "description": "Right Hand of Action also applies for you, and gives double its bonus to you specifically."
        }),
        new TalentEnhancementBase(3, <TalentEnhancementModel>{
            "talent": 49,
            "description": ">"
        }),
        new TalentEnhancementBase(4, <TalentEnhancementModel>{
            "talent": 79,
            "description": "Sleepin on the Job also counts for Skilling AFK Gains rate, as opposed to just Fighting AFK Gains."
        }),
        new TalentEnhancementBase(5, <TalentEnhancementModel>{
            "talent": 146,
            "description": "Apocalypse Chow now has 'Super Chows' at 100M Blood Berserker kills. Each one gives 1.1x cooking spd on all characters. {"
        }),
        new TalentEnhancementBase(6, <TalentEnhancementModel>{
            "talent": 165,
            "description": "Knightly Disciple lasts 20 sec longer than normal."
        }),
        new TalentEnhancementBase(7, <TalentEnhancementModel>{
            "talent": 318,
            "description": "Plunderous mobs spawn twice as often. Also, if your flag has more than 100 coins, you get a guaranteed Plunder Mob at the cost of 25 coins."
        }),
        new TalentEnhancementBase(8, <TalentEnhancementModel>{
            "talent": 362,
            "description": "+25 Max to whale summons, and +500px range. Also, all Beast Master kills have a 50% chance to reduce incubator time by 3 sec."
        }),
        new TalentEnhancementBase(9, <TalentEnhancementModel>{
            "talent": 497,
            "description": "Radiant Chainbolt loses less dmg every bounce. More specifically, it does 15% less dmg per bounce instead of 25% less per bounce."
        }),
        new TalentEnhancementBase(10, <TalentEnhancementModel>{
            "talent": 536,
            "description": "Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left."
        })    
]
}
