import { BookLeastModel } from '../model/bookLeastModel';
import { BookMostModel } from '../model/bookMostModel';
import { TalentBookLevelsRecordModel } from '../model/talentBookLevelsRecordModel';
import { WinnerMultipliersModel } from '../model/winnerMultipliersModel';

export class TalentBookLevelsRecordBase { constructor(public index: number, public data: TalentBookLevelsRecordModel) { } }



export const initTalentBookLevelFacts = () => {
    return [    
        new TalentBookLevelsRecordBase(0, <TalentBookLevelsRecordModel>{
            "least": {
                "base": 101,
                "gemEach": 5,
                "gem": 113,
                "bribe": 18,
                "atom": 7
            },
            "most": {
                "base": 125,
                "artifact": 21,
                "winner": 19,
                "atomEach": 10,
                "atom": 7,
                "achievementMost": 5,
                "achievementEach": 5,
                "achievement": 145,
                "salt": 4,
                "merit": [
                    2,
                    2
                ]
            },
            "winner": {
                "bonus": 19,
                "times": 3.5,
                "charm": 8,
                "gemEach": 10,
                "gem": 11,
                "artifact": 32,
                "meritMost": 10,
                "merit": [
                    5,
                    4
                ],
                "achievements": [
                    379,
                    373
                ],
                "set": "GODSHARD_SET",
                "bundleEach": 50,
                "bundle": "i"
            }
        })    
]
}
