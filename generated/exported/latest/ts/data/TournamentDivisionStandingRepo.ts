import { TournamentDivisionStandingModel } from '../model/tournamentDivisionStandingModel';

export class TournamentDivisionStandingBase { constructor(public index: number, public data: TournamentDivisionStandingModel) { } }



export const initTournamentDivisionStandingRepo = () => {
    return [    
        new TournamentDivisionStandingBase(0, <TournamentDivisionStandingModel>{
            "name": "Bronze",
            "points": 0,
            "season": 7
        }),
        new TournamentDivisionStandingBase(1, <TournamentDivisionStandingModel>{
            "name": "Silver",
            "points": 3,
            "season": 7
        }),
        new TournamentDivisionStandingBase(2, <TournamentDivisionStandingModel>{
            "name": "Gold",
            "points": 13,
            "season": 7
        })    
]
}
