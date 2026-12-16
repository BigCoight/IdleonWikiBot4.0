import { TournamentRaidModel } from '../model/tournamentRaidModel';

export class TournamentRaidBase { constructor(public index: number, public data: TournamentRaidModel) { } }



export const initTournamentRaidDifficultyRepo = () => {
    return [    
        new TournamentRaidBase(0, <TournamentRaidModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach"
        }),
        new TournamentRaidBase(1, <TournamentRaidModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths"
        }),
        new TournamentRaidBase(2, <TournamentRaidModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave"
        })    
]
}
