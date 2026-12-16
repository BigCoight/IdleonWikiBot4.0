import { TournamentDivisionStandingModel } from '../model/tournamentDivisionStandingModel';

export class TournamentDivisionStandingBase { constructor(public index: number, public data: TournamentDivisionStandingModel) { } }



export const initTournamentDivisionStandingRepo = () => {
    return [    
        new TournamentDivisionStandingBase(0, <TournamentDivisionStandingModel>{
            "name": "Bronze",
            "points": 0,
            "season": 6
        }),
        new TournamentDivisionStandingBase(1, <TournamentDivisionStandingModel>{
            "name": "Silver",
            "points": 16,
            "season": 6
        }),
        new TournamentDivisionStandingBase(2, <TournamentDivisionStandingModel>{
            "name": "Gold",
            "points": 112,
            "season": 6
        })    
]
}
