import { TournamentSeasonModel } from '../model/tournamentSeasonModel';

export class TournamentSeasonBase { constructor(public index: number, public data: TournamentSeasonModel) { } }



export const initTournamentSeasonRepo = () => {
    return [    
        new TournamentSeasonBase(0, <TournamentSeasonModel>{
            "season": 5,
            "end": "2026-10-18T20:00:00Z",
            "start": undefined,
            "firstDay": 239,
            "lastDay": 246,
            "divisionPoints": [
                0,
                15,
                87
            ]
        }),
        new TournamentSeasonBase(1, <TournamentSeasonModel>{
            "season": 6,
            "end": "2026-12-13T20:00:00Z",
            "start": "2026-10-18T20:00:00Z",
            "firstDay": 247,
            "lastDay": 300,
            "divisionPoints": [
                0,
                999,
                9999
            ]
        }),
        new TournamentSeasonBase(2, <TournamentSeasonModel>{
            "season": 7,
            "end": "2027-01-03T20:00:00Z",
            "start": "2026-12-13T20:00:00Z",
            "firstDay": 301,
            "lastDay": 304,
            "divisionPoints": [
                0,
                3,
                13
            ]
        })    
]
}
