import { TournamentRosterEntryModel } from '../model/tournamentRosterEntryModel';

export class TournamentRosterEntryBase { constructor(public index: number, public data: TournamentRosterEntryModel) { } }



export const initTournamentRosterRepo = () => {
    return [    
        new TournamentRosterEntryBase(0, <TournamentRosterEntryModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "entry": "Equinox Broadbass",
            "name": "Equinox Broadbass",
            "count": 29
        }),
        new TournamentRosterEntryBase(1, <TournamentRosterEntryModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "entry": "Equinox Broadbass",
            "name": "Equinox Broadbass",
            "count": 19
        }),
        new TournamentRosterEntryBase(2, <TournamentRosterEntryModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "entry": "Equinox Broadbass+",
            "name": "Equinox Broadbass",
            "count": 6
        }),
        new TournamentRosterEntryBase(3, <TournamentRosterEntryModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "entry": "Pufferblob",
            "name": "Pufferblob",
            "count": 26
        }),
        new TournamentRosterEntryBase(4, <TournamentRosterEntryModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "entry": "Pufferblob+",
            "name": "Pufferblob",
            "count": 5
        }),
        new TournamentRosterEntryBase(5, <TournamentRosterEntryModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "entry": "Whallamus+",
            "name": "Whallamus",
            "count": 3
        }),
        new TournamentRosterEntryBase(6, <TournamentRosterEntryModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "entry": "Equinox Broadbass+",
            "name": "Equinox Broadbass",
            "count": 43
        }),
        new TournamentRosterEntryBase(7, <TournamentRosterEntryModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "entry": "Pufferblob+",
            "name": "Pufferblob",
            "count": 59
        }),
        new TournamentRosterEntryBase(8, <TournamentRosterEntryModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "entry": "Whallamus+",
            "name": "Whallamus",
            "count": 14
        }),
        new TournamentRosterEntryBase(9, <TournamentRosterEntryModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "entry": "Guppy+",
            "name": "Guppy",
            "count": 1
        })    
]
}
