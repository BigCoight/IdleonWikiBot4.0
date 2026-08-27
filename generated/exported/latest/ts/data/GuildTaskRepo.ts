import { GuildTaskModel } from '../model/guildTaskModel';

export class GuildTaskBase { constructor(public index: number, public data: GuildTaskModel) { } }



export const initGuildTaskRepo = () => {
    return [    
        new GuildTaskBase(0, <GuildTaskModel>{
            "name": "Defeat Monsters",
            "quantity": 300,
            "guildPoints": 10
        }),
        new GuildTaskBase(1, <GuildTaskModel>{
            "name": "W1 Daily Task",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(2, <GuildTaskModel>{
            "name": "W2 Daily Task",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(3, <GuildTaskModel>{
            "name": "Defeat any Boss",
            "quantity": 20,
            "guildPoints": 30
        }),
        new GuildTaskBase(4, <GuildTaskModel>{
            "name": "Claim 5+ Hour AFK gain",
            "quantity": 35,
            "guildPoints": 30
        }),
        new GuildTaskBase(5, <GuildTaskModel>{
            "name": "Claim Guild Points",
            "quantity": 250,
            "guildPoints": 30
        }),
        new GuildTaskBase(6, <GuildTaskModel>{
            "name": "Choppin Minigame Score",
            "quantity": 20,
            "guildPoints": 10
        }),
        new GuildTaskBase(7, <GuildTaskModel>{
            "name": "Pick up Item Drops",
            "quantity": 300,
            "guildPoints": 10
        }),
        new GuildTaskBase(8, <GuildTaskModel>{
            "name": "Play W1 Colosseum",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(9, <GuildTaskModel>{
            "name": "Play W2 Colosseum",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(10, <GuildTaskModel>{
            "name": "Defeat a World Boss",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(11, <GuildTaskModel>{
            "name": "Fishing Minigame Score",
            "quantity": 4,
            "guildPoints": 10
        }),
        new GuildTaskBase(12, <GuildTaskModel>{
            "name": "Sign Post Office Order",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(13, <GuildTaskModel>{
            "name": "Catching Minigame Score",
            "quantity": 11,
            "guildPoints": 10
        }),
        new GuildTaskBase(14, <GuildTaskModel>{
            "name": "Mining Minigame Score",
            "quantity": 5,
            "guildPoints": 10
        }),
        new GuildTaskBase(15, <GuildTaskModel>{
            "name": "Play Party Dungeon",
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(16, <GuildTaskModel>{
            "name": "Filler",
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(17, <GuildTaskModel>{
            "name": "Filler",
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(18, <GuildTaskModel>{
            "name": "Filler",
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(19, <GuildTaskModel>{
            "name": "Filler",
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(20, <GuildTaskModel>{
            "name": "Filler",
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(21, <GuildTaskModel>{
            "name": "Collect Cards",
            "quantity": 25,
            "guildPoints": 30
        }),
        new GuildTaskBase(22, <GuildTaskModel>{
            "name": "Defeat Crystal Mobs",
            "quantity": 5,
            "guildPoints": 30
        }),
        new GuildTaskBase(23, <GuildTaskModel>{
            "name": "Defeat a Chaotic Boss",
            "quantity": 1,
            "guildPoints": 30
        }),
        new GuildTaskBase(24, <GuildTaskModel>{
            "name": "Play Party Dungeons",
            "quantity": 4,
            "guildPoints": 30
        }),
        new GuildTaskBase(25, <GuildTaskModel>{
            "name": "Filler",
            "quantity": 17,
            "guildPoints": 30
        })    
]
}
