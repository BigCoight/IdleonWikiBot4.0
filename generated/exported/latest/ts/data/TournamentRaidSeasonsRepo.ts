import { TournamentRaidSeasonsModel } from '../model/tournamentRaidSeasonsModel';

export class TournamentRaidSeasonsBase { constructor(public index: number, public data: TournamentRaidSeasonsModel) { } }



export const initTournamentRaidSeasonsRepo = () => {
    return [    
        new TournamentRaidSeasonsBase(0, <TournamentRaidSeasonsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "seasons": [
                6,
                7
            ]
        }),
        new TournamentRaidSeasonsBase(1, <TournamentRaidSeasonsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "seasons": [
                6,
                7
            ]
        }),
        new TournamentRaidSeasonsBase(2, <TournamentRaidSeasonsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "seasons": [
                6,
                7
            ]
        })    
]
}
