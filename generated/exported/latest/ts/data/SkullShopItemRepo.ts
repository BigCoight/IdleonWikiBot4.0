import { GameText } from '../model/gameText';
import { SkullShopItemModel } from '../model/skullShopItemModel';

export class SkullShopItemBase { constructor(public index: number, public data: SkullShopItemModel) { } }



export const initSkullShopItemRepo = () => {
    return [    
        new SkullShopItemBase(0, <SkullShopItemModel>{
            "description": new GameText("Get_a_random_time_candy!_Pick_it|up_off_the_floor."),
            "baseCost": 5,
            "costInc": 1,
            "rewardId": new GameText("Timecandy#"),
            "qty": 1
        }),
        new SkullShopItemBase(1, <SkullShopItemModel>{
            "description": new GameText("Get_a_black_pearl,_gives_Skill|EXP!_Pick_it_up_off_the_floor."),
            "baseCost": 9,
            "costInc": 1,
            "rewardId": new GameText("Pearl4"),
            "qty": 1
        }),
        new SkullShopItemBase(2, <SkullShopItemModel>{
            "description": new GameText("Get_a_white_pearl,_gives_Class|EXP!_Pick_it_up_off_the_floor."),
            "baseCost": 10,
            "costInc": 1,
            "rewardId": new GameText("Pearl5"),
            "qty": 1
        }),
        new SkullShopItemBase(3, <SkullShopItemModel>{
            "description": new GameText("Your_next_kill_spawns_1_Crystal|Mob!_Expires_at_end_of_day!"),
            "baseCost": 3,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 1
        }),
        new SkullShopItemBase(4, <SkullShopItemModel>{
            "description": new GameText("Get_a_Dungeon_Loot_Dice!_Pick_it|up_off_the_floor."),
            "baseCost": 6,
            "costInc": 1,
            "rewardId": new GameText("LootDice"),
            "qty": 1
        }),
        new SkullShopItemBase(5, <SkullShopItemModel>{
            "description": new GameText("Get_10_Balls!_They're_put_right|into_the_arcade!"),
            "baseCost": 4,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 6
        }),
        new SkullShopItemBase(6, <SkullShopItemModel>{
            "description": new GameText("Get_2_Library_Checkouts!_It's_put|right_into_the_library!"),
            "baseCost": 8,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 2
        }),
        new SkullShopItemBase(7, <SkullShopItemModel>{
            "description": new GameText("Complete_1_Refinery_Cycle_auto-|matically,_right_here_right_now!"),
            "baseCost": 1,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 1
        }),
        new SkullShopItemBase(8, <SkullShopItemModel>{
            "description": new GameText("Get_2_Mob_Eggs!_Pick_them_up_off|the_floor."),
            "baseCost": 8,
            "costInc": 1,
            "rewardId": new GameText("PetEgg"),
            "qty": 2
        }),
        new SkullShopItemBase(9, <SkullShopItemModel>{
            "description": new GameText("Get_3_Kitchen_Ladles!_Pick_them|up_off_the_floor."),
            "baseCost": 5,
            "costInc": 1,
            "rewardId": new GameText("Ladle"),
            "qty": 3
        }),
        new SkullShopItemBase(10, <SkullShopItemModel>{
            "description": new GameText("1%_Chance_to_permanently_unlock|the_3rd_Killroy_Weekly_Fight!"),
            "baseCost": 4,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 1
        }),
        new SkullShopItemBase(11, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_Artifact_Find|Chance!_Current_bonus_is_{x"),
            "baseCost": 9,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 2
        }),
        new SkullShopItemBase(12, <SkullShopItemModel>{
            "description": new GameText("Adds_1_nugget_to_your_Shovel|in_Gaming,_go_dig_it_up!"),
            "baseCost": 5,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 1
        }),
        new SkullShopItemBase(13, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_Crop_Evolution|Chance!_Current_bonus_is_{x"),
            "baseCost": 6,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 2
        }),
        new SkullShopItemBase(14, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_Jade_Gain!|Current_bonus_is_{x"),
            "baseCost": 7,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 3
        }),
        new SkullShopItemBase(15, <SkullShopItemModel>{
            "description": new GameText("5%_Chance_for_+1_Grade_for|your_Gallery_in_World_7!"),
            "baseCost": 15,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 1
        }),
        new SkullShopItemBase(16, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_the_drops|of_Masterclasses_by_{x"),
            "baseCost": 7,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 2
        }),
        new SkullShopItemBase(17, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_EXP_gain|for_all_World_7_skills_by_{x"),
            "baseCost": 6,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 1
        }),
        new SkullShopItemBase(18, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_daily_coral|gain_by_+{%"),
            "baseCost": 10,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 2
        }),
        new SkullShopItemBase(19, <SkullShopItemModel>{
            "description": new GameText("Permanently_boosts_something...|Current_bonus_is_{x"),
            "baseCost": 12,
            "costInc": 0,
            "rewardId": new GameText("Timecandy1"),
            "qty": 3
        })    
]
}
