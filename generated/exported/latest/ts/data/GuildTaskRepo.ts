import { GameText } from '../model/gameText';
import { GuildTaskModel } from '../model/guildTaskModel';

export class GuildTaskBase { constructor(public index: number, public data: GuildTaskModel) { } }



export const initGuildTaskRepo = () => {
    return [    
        new GuildTaskBase(0, <GuildTaskModel>{
            "name": new GameText("Defeat_Monsters"),
            "quantity": 300,
            "guildPoints": 10
        }),
        new GuildTaskBase(1, <GuildTaskModel>{
            "name": new GameText("W1_Daily_Task"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(2, <GuildTaskModel>{
            "name": new GameText("W2_Daily_Task"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(3, <GuildTaskModel>{
            "name": new GameText("Defeat_any_Boss"),
            "quantity": 20,
            "guildPoints": 30
        }),
        new GuildTaskBase(4, <GuildTaskModel>{
            "name": new GameText("Claim_5+_Hour_AFK_gain"),
            "quantity": 35,
            "guildPoints": 30
        }),
        new GuildTaskBase(5, <GuildTaskModel>{
            "name": new GameText("Claim_Guild_Points"),
            "quantity": 250,
            "guildPoints": 30
        }),
        new GuildTaskBase(6, <GuildTaskModel>{
            "name": new GameText("Choppin_Minigame_Score"),
            "quantity": 20,
            "guildPoints": 10
        }),
        new GuildTaskBase(7, <GuildTaskModel>{
            "name": new GameText("Pick_up_Item_Drops"),
            "quantity": 300,
            "guildPoints": 10
        }),
        new GuildTaskBase(8, <GuildTaskModel>{
            "name": new GameText("Play_W1_Colosseum"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(9, <GuildTaskModel>{
            "name": new GameText("Play_W2_Colosseum"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(10, <GuildTaskModel>{
            "name": new GameText("Defeat_a_World_Boss"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(11, <GuildTaskModel>{
            "name": new GameText("Fishing_Minigame_Score"),
            "quantity": 4,
            "guildPoints": 10
        }),
        new GuildTaskBase(12, <GuildTaskModel>{
            "name": new GameText("Sign_Post_Office_Order"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(13, <GuildTaskModel>{
            "name": new GameText("Catching_Minigame_Score"),
            "quantity": 11,
            "guildPoints": 10
        }),
        new GuildTaskBase(14, <GuildTaskModel>{
            "name": new GameText("Mining_Minigame_Score"),
            "quantity": 5,
            "guildPoints": 10
        }),
        new GuildTaskBase(15, <GuildTaskModel>{
            "name": new GameText("Play_Party_Dungeon"),
            "quantity": 1,
            "guildPoints": 10
        }),
        new GuildTaskBase(16, <GuildTaskModel>{
            "name": new GameText("Filler"),
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(17, <GuildTaskModel>{
            "name": new GameText("Filler"),
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(18, <GuildTaskModel>{
            "name": new GameText("Filler"),
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(19, <GuildTaskModel>{
            "name": new GameText("Filler"),
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(20, <GuildTaskModel>{
            "name": new GameText("Filler"),
            "quantity": 15,
            "guildPoints": 10
        }),
        new GuildTaskBase(21, <GuildTaskModel>{
            "name": new GameText("Collect_Cards"),
            "quantity": 25,
            "guildPoints": 30
        }),
        new GuildTaskBase(22, <GuildTaskModel>{
            "name": new GameText("Defeat_Crystal_Mobs"),
            "quantity": 5,
            "guildPoints": 30
        }),
        new GuildTaskBase(23, <GuildTaskModel>{
            "name": new GameText("Defeat_a_Chaotic_Boss"),
            "quantity": 1,
            "guildPoints": 30
        }),
        new GuildTaskBase(24, <GuildTaskModel>{
            "name": new GameText("Play_Party_Dungeons"),
            "quantity": 4,
            "guildPoints": 30
        }),
        new GuildTaskBase(25, <GuildTaskModel>{
            "name": new GameText("Filler"),
            "quantity": 17,
            "guildPoints": 30
        })    
]
}
