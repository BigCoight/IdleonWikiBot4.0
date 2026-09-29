import { GameText } from '../model/gameText';
import { TalentLibraryVipModel } from '../model/talentLibraryVipModel';

export class TalentLibraryVipBase { constructor(public index: number, public data: TalentLibraryVipModel) { } }



export const initTalentLibraryVipRepo = () => {
    return [    
        new TalentLibraryVipBase(0, <TalentLibraryVipModel>{
            "index": 0,
            "talentId": 641,
            "talentName": new GameText("TIPTOE_QUICKNESS"),
            "membershipRequired": 1
        }),
        new TalentLibraryVipBase(1, <TalentLibraryVipModel>{
            "index": 1,
            "talentId": 642,
            "talentName": new GameText("UBERCHARGED_HEALTH"),
            "membershipRequired": 10
        }),
        new TalentLibraryVipBase(2, <TalentLibraryVipModel>{
            "index": 2,
            "talentId": 643,
            "talentName": new GameText("COINS_FOR_CHARON"),
            "membershipRequired": 30
        }),
        new TalentLibraryVipBase(3, <TalentLibraryVipModel>{
            "index": 3,
            "talentId": 644,
            "talentName": new GameText("AMERICAN_TIPPER"),
            "membershipRequired": 75
        }),
        new TalentLibraryVipBase(4, <TalentLibraryVipModel>{
            "index": 4,
            "talentId": 645,
            "talentName": new GameText("OVERACCURATE_CRIT"),
            "membershipRequired": 125
        }),
        new TalentLibraryVipBase(5, <TalentLibraryVipModel>{
            "index": 5,
            "talentId": 646,
            "talentName": new GameText("ANCIENT_MULTITOOL"),
            "membershipRequired": 500
        }),
        new TalentLibraryVipBase(6, <TalentLibraryVipModel>{
            "index": 6,
            "talentId": 647,
            "talentName": new GameText("STATUE_METALLURGY"),
            "membershipRequired": 1000
        })    
]
}
