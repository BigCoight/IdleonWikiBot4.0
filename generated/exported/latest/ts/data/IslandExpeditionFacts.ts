import { GameText } from '../model/gameText';
import { IslandExpeditionModel } from '../model/islandExpeditionModel';

export class IslandExpeditionBase { constructor(public index: number, public data: IslandExpeditionModel) { } }



export const initIslandExpeditionFacts = () => {
    return [    
        new IslandExpeditionBase(0, <IslandExpeditionModel>{
            "index": 0,
            "name": new GameText("TRASH"),
            "description": new GameText("Trade_garbage_that_washs_up_each_day_for_items"),
            "costs": [
                10,
                25,
                55,
                110,
                210,
                510
            ]
        }),
        new IslandExpeditionBase(1, <IslandExpeditionModel>{
            "index": 1,
            "name": new GameText("RANDO"),
            "description": new GameText("Guaranteed_Random_Event_once_a_week"),
            "costs": [
                12,
                27,
                57,
                112,
                212,
                512
            ]
        }),
        new IslandExpeditionBase(2, <IslandExpeditionModel>{
            "index": 2,
            "name": new GameText("CRYSTAL"),
            "description": new GameText("Fight_daily_giant_crystal_mobs_that_drop_candy"),
            "costs": [
                15,
                30,
                60,
                115,
                215,
                515
            ]
        }),
        new IslandExpeditionBase(3, <IslandExpeditionModel>{
            "index": 3,
            "name": new GameText("SEASALT"),
            "description": new GameText("Catch_legendary_fish_for_crafting_World_6_equips"),
            "costs": [
                50,
                65,
                95,
                150,
                250,
                550
            ]
        }),
        new IslandExpeditionBase(4, <IslandExpeditionModel>{
            "index": 4,
            "name": new GameText("SHIMMER"),
            "description": new GameText("Do_Weekly_Challenges_for_Shimmer_Upgrades"),
            "costs": [
                25,
                40,
                70,
                125,
                225,
                525
            ]
        }),
        new IslandExpeditionBase(5, <IslandExpeditionModel>{
            "index": 5,
            "name": new GameText("FRACTAL"),
            "description": new GameText("Dump_your_time_candy_here_for..._nothing...?"),
            "costs": [
                70,
                85,
                115,
                170,
                270,
                570
            ]
        })    
]
}
