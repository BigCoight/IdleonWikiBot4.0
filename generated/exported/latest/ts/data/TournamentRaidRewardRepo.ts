import { TournamentRaidRewardModel } from '../model/tournamentRaidRewardModel';

export class TournamentRaidRewardBase { constructor(public index: number, public data: TournamentRaidRewardModel) { } }



export const initTournamentRaidRewardRepo = () => {
    return [    
        new TournamentRaidRewardBase(0, <TournamentRaidRewardModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "name": "Equinox Broadbass",
            "chance": 0.1,
            "date": "2026-12-13"
        }),
        new TournamentRaidRewardBase(1, <TournamentRaidRewardModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "name": "Equinox Broadbass",
            "chance": 0.125,
            "date": "2026-12-13"
        }),
        new TournamentRaidRewardBase(2, <TournamentRaidRewardModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "name": "Whallamus",
            "chance": 0.05,
            "date": "2026-12-13"
        }),
        new TournamentRaidRewardBase(3, <TournamentRaidRewardModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "name": "Equinox Broadbass",
            "chance": 0.25,
            "date": "2026-12-13"
        }),
        new TournamentRaidRewardBase(4, <TournamentRaidRewardModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "name": "Whallamus",
            "chance": 0.1,
            "date": "2026-12-13"
        }),
        new TournamentRaidRewardBase(5, <TournamentRaidRewardModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "name": "Guppy",
            "chance": 0.0125,
            "date": "2026-12-13"
        })    
]
}
