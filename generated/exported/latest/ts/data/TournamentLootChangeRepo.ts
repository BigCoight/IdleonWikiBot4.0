import { TournamentLootChangeModel } from '../model/tournamentLootChangeModel';
import { TournamentLootShareModel } from '../model/tournamentLootShareModel';

export class TournamentLootChangeBase { constructor(public index: number, public data: TournamentLootChangeModel) { } }



export const initTournamentLootChangeRepo = () => {
    return [    
        new TournamentLootChangeBase(0, <TournamentLootChangeModel>{
            "difficulty": "Beginner Raid",
            "date": "2026-10-14",
            "loot": [
                {
                    "name": "Magician Grub",
                    "chance": 0.05
                }
            ]
        }),
        new TournamentLootChangeBase(1, <TournamentLootChangeModel>{
            "difficulty": "Beginner Raid",
            "date": "2026-10-22",
            "loot": [
                {
                    "name": "Equinox Broadbass",
                    "chance": 0.1
                }
            ]
        }),
        new TournamentLootChangeBase(2, <TournamentLootChangeModel>{
            "difficulty": "Veteran Raid",
            "date": "2026-10-14",
            "loot": [
                {
                    "name": "Magician Grub",
                    "chance": 0.06666666666666667
                },
                {
                    "name": "Imperial Ogre",
                    "chance": 0.03333333333333333
                }
            ]
        }),
        new TournamentLootChangeBase(3, <TournamentLootChangeModel>{
            "difficulty": "Veteran Raid",
            "date": "2026-10-22",
            "loot": [
                {
                    "name": "Equinox Broadbass",
                    "chance": 0.125
                },
                {
                    "name": "Whallamus",
                    "chance": 0.05
                }
            ]
        }),
        new TournamentLootChangeBase(4, <TournamentLootChangeModel>{
            "difficulty": "Nightmare Raid",
            "date": "2026-10-14",
            "loot": [
                {
                    "name": "Magician Grub",
                    "chance": 0.1
                },
                {
                    "name": "Imperial Ogre",
                    "chance": 0.04
                },
                {
                    "name": "Pipsqueak",
                    "chance": 0.02
                }
            ]
        }),
        new TournamentLootChangeBase(5, <TournamentLootChangeModel>{
            "difficulty": "Nightmare Raid",
            "date": "2026-10-22",
            "loot": [
                {
                    "name": "Equinox Broadbass",
                    "chance": 0.25
                },
                {
                    "name": "Whallamus",
                    "chance": 0.1
                },
                {
                    "name": "Guppy",
                    "chance": 0.0125
                }
            ]
        })    
]
}
