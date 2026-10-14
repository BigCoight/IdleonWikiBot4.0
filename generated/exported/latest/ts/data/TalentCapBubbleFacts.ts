import { TalentCapBubbleModel } from '../model/talentCapBubbleModel';

export class TalentCapBubbleBase { constructor(public index: number, public data: TalentCapBubbleModel) { } }



export const initTalentCapBubbleFacts = () => {
    return [    
        new TalentCapBubbleBase(0, <TalentCapBubbleModel>{
            "talent": 625,
            "least": 1,
            "bubble": "STAMP TRAMP",
            "meal": "Buncha Banana"
        })    
]
}
