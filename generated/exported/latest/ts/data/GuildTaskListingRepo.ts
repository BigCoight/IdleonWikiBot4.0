import { GameText } from '../model/gameText';
import { GuildTaskListingModel } from '../model/guildTaskListingModel';

export class GuildTaskListingBase { constructor(public index: number, public data: GuildTaskListingModel) { } }



export const initGuildTaskListingRepo = () => {
    return [    
        new GuildTaskListingBase(0, <GuildTaskListingModel>{
            "name": new GameText("Defeat_Monsters"),
            "quantity": 300,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(1, <GuildTaskListingModel>{
            "name": new GameText("W1_Daily_Task"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(2, <GuildTaskListingModel>{
            "name": new GameText("W2_Daily_Task"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(3, <GuildTaskListingModel>{
            "name": new GameText("Defeat_any_Boss"),
            "quantity": 20,
            "guildPoints": 30,
            "kind": "weekly"
        }),
        new GuildTaskListingBase(4, <GuildTaskListingModel>{
            "name": new GameText("Claim_5+_Hour_AFK_gain"),
            "quantity": 35,
            "guildPoints": 30,
            "kind": "weekly"
        }),
        new GuildTaskListingBase(5, <GuildTaskListingModel>{
            "name": new GameText("Claim_Guild_Points"),
            "quantity": 250,
            "guildPoints": 30,
            "kind": "weekly"
        }),
        new GuildTaskListingBase(6, <GuildTaskListingModel>{
            "name": new GameText("Choppin_Minigame_Score"),
            "quantity": 20,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(7, <GuildTaskListingModel>{
            "name": new GameText("Pick_up_Item_Drops"),
            "quantity": 300,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(8, <GuildTaskListingModel>{
            "name": new GameText("Play_W1_Colosseum"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(9, <GuildTaskListingModel>{
            "name": new GameText("Play_W2_Colosseum"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(10, <GuildTaskListingModel>{
            "name": new GameText("Defeat_a_World_Boss"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(11, <GuildTaskListingModel>{
            "name": new GameText("Fishing_Minigame_Score"),
            "quantity": 4,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(12, <GuildTaskListingModel>{
            "name": new GameText("Sign_Post_Office_Order"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(13, <GuildTaskListingModel>{
            "name": new GameText("Catching_Minigame_Score"),
            "quantity": 11,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(14, <GuildTaskListingModel>{
            "name": new GameText("Mining_Minigame_Score"),
            "quantity": 5,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(15, <GuildTaskListingModel>{
            "name": new GameText("Play_Party_Dungeon"),
            "quantity": 1,
            "guildPoints": 10,
            "kind": "daily"
        }),
        new GuildTaskListingBase(16, <GuildTaskListingModel>{
            "name": new GameText("Collect_Cards"),
            "quantity": 25,
            "guildPoints": 30,
            "kind": "weekly"
        }),
        new GuildTaskListingBase(17, <GuildTaskListingModel>{
            "name": new GameText("Defeat_Crystal_Mobs"),
            "quantity": 5,
            "guildPoints": 30,
            "kind": "weekly"
        }),
        new GuildTaskListingBase(18, <GuildTaskListingModel>{
            "name": new GameText("Defeat_a_Chaotic_Boss"),
            "quantity": 1,
            "guildPoints": 30,
            "kind": "weekly"
        }),
        new GuildTaskListingBase(19, <GuildTaskListingModel>{
            "name": new GameText("Play_Party_Dungeons"),
            "quantity": 4,
            "guildPoints": 30,
            "kind": "weekly"
        })    
]
}
