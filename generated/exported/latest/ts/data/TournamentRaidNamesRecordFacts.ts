import { TournamentRaidNamesRecordModel } from '../model/tournamentRaidNamesRecordModel';

export class TournamentRaidNamesRecordBase { constructor(public index: number, public data: TournamentRaidNamesRecordModel) { } }



export const initTournamentRaidNamesRecordFacts = () => {
    return [    
        new TournamentRaidNamesRecordBase(0, <TournamentRaidNamesRecordModel>{
            "names": [
                "Bubble Beach",
                "Colder Depths",
                "The Watery Grave"
            ],
            "labels": [
                "BEGINNER RAID",
                "VETERAN RAID",
                "NIGHTMARE RAID"
            ]
        })    
]
}
