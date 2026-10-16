import { TournamentDivisionModel } from '../model/tournamentDivisionModel';

export class TournamentDivisionBase { constructor(public index: number, public data: TournamentDivisionModel) { } }



export const initTournamentDivisionRepo = () => {
    return [    
        new TournamentDivisionBase(0, <TournamentDivisionModel>{
            "index": 0,
            "name": "Bronze"
        }),
        new TournamentDivisionBase(1, <TournamentDivisionModel>{
            "index": 1,
            "name": "Silver"
        }),
        new TournamentDivisionBase(2, <TournamentDivisionModel>{
            "index": 2,
            "name": "Gold"
        }),
        new TournamentDivisionBase(3, <TournamentDivisionModel>{
            "index": 3,
            "name": "Diamond"
        }),
        new TournamentDivisionBase(4, <TournamentDivisionModel>{
            "index": 4,
            "name": "Master"
        })    
]
}
