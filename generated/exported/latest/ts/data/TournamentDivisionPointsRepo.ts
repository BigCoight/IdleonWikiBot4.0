import { TournamentDivisionPointsModel } from '../model/tournamentDivisionPointsModel';

export class TournamentDivisionPointsBase { constructor(public index: number, public data: TournamentDivisionPointsModel) { } }



export const initTournamentDivisionPointsRepo = () => {
    return [    
        new TournamentDivisionPointsBase(0, <TournamentDivisionPointsModel>{
            "index": 0,
            "points": 0,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentDivisionPointsBase(1, <TournamentDivisionPointsModel>{
            "index": 1,
            "points": 8,
            "taken": "2026-11-02T03:02:51Z"
        }),
        new TournamentDivisionPointsBase(2, <TournamentDivisionPointsModel>{
            "index": 2,
            "points": 34,
            "taken": "2026-11-02T03:02:51Z"
        })    
]
}
