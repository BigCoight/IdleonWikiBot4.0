import { TournamentSeasonListingModel } from '../model/tournamentSeasonListingModel';

export class TournamentSeasonListingBase { constructor(public index: number, public data: TournamentSeasonListingModel) { } }



export const initTournamentSeasonListingRepo = () => {
    return [    
        new TournamentSeasonListingBase(0, <TournamentSeasonListingModel>{
            "season": 5,
            "start": undefined,
            "end": "2026-10-18T20:00:00Z"
        }),
        new TournamentSeasonListingBase(1, <TournamentSeasonListingModel>{
            "season": 6,
            "start": "2026-10-18T20:00:00Z",
            "end": "2026-12-13T20:00:00Z"
        }),
        new TournamentSeasonListingBase(2, <TournamentSeasonListingModel>{
            "season": 7,
            "start": "2026-12-13T20:00:00Z",
            "end": "2027-01-03T20:00:00Z"
        })    
]
}
