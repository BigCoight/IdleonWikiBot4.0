import { TournamentDivisionPointsModel } from '../model/tournamentDivisionPointsModel';

export class TournamentDivisionPointsBase { constructor(public index: number, public data: TournamentDivisionPointsModel) { } }



export const initTournamentDivisionPointsRepo = () => {
    return [    
        new TournamentDivisionPointsBase(0, <TournamentDivisionPointsModel>{
            "index": 0,
            "points": 0,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentDivisionPointsBase(1, <TournamentDivisionPointsModel>{
            "index": 1,
            "points": 16,
            "taken": "2026-12-14T03:01:41Z"
        }),
        new TournamentDivisionPointsBase(2, <TournamentDivisionPointsModel>{
            "index": 2,
            "points": 112,
            "taken": "2026-12-14T03:01:41Z"
        })    
]
}
