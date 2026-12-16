import { GameText } from '../model/gameText';
import { JusticeSpeakerModel } from '../model/justiceSpeakerModel';

export class JusticeSpeakerBase { constructor(public index: number, public data: JusticeSpeakerModel) { } }



export const initJusticeSpeakerRepo = () => {
    return [    
        new JusticeSpeakerBase(0, <JusticeSpeakerModel>{
            "index": 0,
            "name": new GameText("Little_Timmy")
        }),
        new JusticeSpeakerBase(1, <JusticeSpeakerModel>{
            "index": 1,
            "name": new GameText("Reainmated_Hand")
        }),
        new JusticeSpeakerBase(2, <JusticeSpeakerModel>{
            "index": 2,
            "name": new GameText("Head_Honcho_of_Big_Biz_LLC")
        }),
        new JusticeSpeakerBase(3, <JusticeSpeakerModel>{
            "index": 3,
            "name": new GameText("Mister_Bribe")
        }),
        new JusticeSpeakerBase(4, <JusticeSpeakerModel>{
            "index": 4,
            "name": new GameText("The_Harbinger")
        }),
        new JusticeSpeakerBase(5, <JusticeSpeakerModel>{
            "index": 5,
            "name": new GameText("Retirement_Chester")
        }),
        new JusticeSpeakerBase(6, <JusticeSpeakerModel>{
            "index": 6,
            "name": new GameText("Scripticus")
        }),
        new JusticeSpeakerBase(7, <JusticeSpeakerModel>{
            "index": 7,
            "name": new GameText("Esquire_Bored_Bean")
        }),
        new JusticeSpeakerBase(8, <JusticeSpeakerModel>{
            "index": 8,
            "name": new GameText("The_Gratefulbinger")
        }),
        new JusticeSpeakerBase(9, <JusticeSpeakerModel>{
            "index": 9,
            "name": new GameText("Cool_Bird")
        }),
        new JusticeSpeakerBase(10, <JusticeSpeakerModel>{
            "index": 10,
            "name": new GameText("Chippy")
        }),
        new JusticeSpeakerBase(11, <JusticeSpeakerModel>{
            "index": 11,
            "name": new GameText("Ghost")
        }),
        new JusticeSpeakerBase(12, <JusticeSpeakerModel>{
            "index": 12,
            "name": new GameText("Grumblo")
        }),
        new JusticeSpeakerBase(13, <JusticeSpeakerModel>{
            "index": 13,
            "name": new GameText("Fizarre_Drink")
        }),
        new JusticeSpeakerBase(14, <JusticeSpeakerModel>{
            "index": 14,
            "name": new GameText("Rupie_Slug")
        }),
        new JusticeSpeakerBase(15, <JusticeSpeakerModel>{
            "index": 15,
            "name": new GameText("Concerned_Poppy")
        }),
        new JusticeSpeakerBase(16, <JusticeSpeakerModel>{
            "index": 16,
            "name": new GameText("Billionaire_Chester")
        })    
]
}
