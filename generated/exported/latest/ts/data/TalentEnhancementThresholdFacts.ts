import { TalentEnhancementThresholdModel } from '../model/talentEnhancementThresholdModel';

export class TalentEnhancementThresholdBase { constructor(public index: number, public data: TalentEnhancementThresholdModel) { } }



export const initTalentEnhancementThresholdFacts = () => {
    return [    
        new TalentEnhancementThresholdBase(0, <TalentEnhancementThresholdModel>{
            "talent": 42,
            "bonus": 25,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(1, <TalentEnhancementThresholdModel>{
            "talent": 318,
            "bonus": 50,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(2, <TalentEnhancementThresholdModel>{
            "talent": 497,
            "bonus": 75,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(3, <TalentEnhancementThresholdModel>{
            "talent": 79,
            "bonus": 100,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(4, <TalentEnhancementThresholdModel>{
            "talent": 146,
            "bonus": 125,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(5, <TalentEnhancementThresholdModel>{
            "talent": 362,
            "bonus": 150,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(6, <TalentEnhancementThresholdModel>{
            "talent": 43,
            "bonus": 175,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(7, <TalentEnhancementThresholdModel>{
            "talent": 536,
            "bonus": 200,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(8, <TalentEnhancementThresholdModel>{
            "talent": 165,
            "bonus": 225,
            "by": 49
        }),
        new TalentEnhancementThresholdBase(9, <TalentEnhancementThresholdModel>{
            "talent": 35,
            "bonus": 250,
            "by": 49
        })    
]
}
