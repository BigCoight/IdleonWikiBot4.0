import { TournamentSeasonModel } from '../model/tournamentSeasonModel';

export class TournamentSeasonBase { constructor(public index: number, public data: TournamentSeasonModel) { } }



export const initTournamentSeasonRepo = () => {
    return [    
        new TournamentSeasonBase(0, <TournamentSeasonModel>{
            "season": 5,
            "end": "2026-10-18T20:00:00Z",
            "start": undefined,
            "firstDay": 239,
            "lastDay": 240,
            "divisionPoints": [
                0,
                14,
                73
            ]
        })    
]
}
