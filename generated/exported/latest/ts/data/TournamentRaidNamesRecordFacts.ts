import { TournamentRaidNamesRecordModel } from '../model/tournamentRaidNamesRecordModel';

export class TournamentRaidNamesRecordBase { constructor(public index: number, public data: TournamentRaidNamesRecordModel) { } }



export const initTournamentRaidNamesRecordFacts = () => {
    return [    
        new TournamentRaidNamesRecordBase(0, <TournamentRaidNamesRecordModel>{
            "names": [
                "Molten Mayhem",
                "The Burning Tribunal",
                "Hellfire and Fury"
            ],
            "labels": [
                "BEGINNER RAID",
                "VETERAN RAID",
                "NIGHTMARE RAID"
            ]
        })    
]
}
