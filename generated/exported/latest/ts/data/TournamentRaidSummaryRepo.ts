import { TournamentRaidModel } from '../model/tournamentRaidModel';
import { TournamentRaidSummaryModel } from '../model/tournamentRaidSummaryModel';

export class TournamentRaidSummaryBase { constructor(public index: number, public data: TournamentRaidSummaryModel) { } }



export const initTournamentRaidSummaryRepo = () => {
    return [    
        new TournamentRaidSummaryBase(0, <TournamentRaidSummaryModel>{
            "raids": [
                {
                    "difficulty": "Beginner Raid",
                    "raid": "Bubble Beach"
                },
                {
                    "difficulty": "Veteran Raid",
                    "raid": "Colder Depths"
                },
                {
                    "difficulty": "Nightmare Raid",
                    "raid": "The Watery Grave"
                }
            ],
            "date": "2026-12-13"
        })    
]
}
