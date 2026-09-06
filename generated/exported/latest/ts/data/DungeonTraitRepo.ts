import { DungeonTraitSetModel } from '../model/dungeonTraitSetModel';
import { GameText } from '../model/gameText';

export class DungeonTraitSetBase { constructor(public index: number, public data: DungeonTraitSetModel) { } }



export const initDungeonTraitRepo = () => {
    return [    
        new DungeonTraitSetBase(0, <DungeonTraitSetModel>{
            "name": "Beginner Traits",
            "rank": 5,
            "traits": [
                new GameText("+5_Max_HP"),
                new GameText("+3_Base_Damage"),
                new GameText("+5_Max_MP")
            ]
        }),
        new DungeonTraitSetBase(1, <DungeonTraitSetModel>{
            "name": "Kinda Cool Traits",
            "rank": 10,
            "traits": [
                new GameText("Start_each_dungeon_run_with_2_grey_RNG_items"),
                new GameText("Start_each_dungeon_run_with_1_green_RNG_item"),
                new GameText("50%_to_start_each_dungeon_run_with_1_blue_RNG_item")
            ]
        }),
        new DungeonTraitSetBase(2, <DungeonTraitSetModel>{
            "name": "Strategery Traits",
            "rank": 15,
            "traits": [
                new GameText("Each_grey_RNG_item_also_gives_+1%_drop_chance"),
                new GameText("Each_green_RNG_items_also_gives_+1_base_dmg"),
                new GameText("Each_Blue_RNG_item_also_gives_+3_base_mana"),
                new GameText("Each_purple_RNG_item_also_gives_+5_base_dmg")
            ]
        }),
        new DungeonTraitSetBase(3, <DungeonTraitSetModel>{
            "name": "Da Cred Traits",
            "rank": 20,
            "traits": [
                new GameText("Dungeon_Credits_drop_+30%_more_often_from_mobs_and_bosses"),
                new GameText("Dungeon_Flurbos,_the_pink_ones,_drop_+30%_more_often_from_mobs_and_bosses")
            ]
        }),
        new DungeonTraitSetBase(4, <DungeonTraitSetModel>{
            "name": "Drop Drip Traits",
            "rank": 25,
            "traits": [
                new GameText("Enhancers_drop_from_mobs_instead_of_equipment_25%_more_often"),
                new GameText("Equipment_drop_from_mobs_instead_of_enhancers_25%_more_often"),
                new GameText("Weapons_drop_instead_of_armor_~_jewelry_25%_more_often"),
                new GameText("Armor_~_jewelry_drop_instead_of_weapons_25%_more_often")
            ]
        }),
        new DungeonTraitSetBase(5, <DungeonTraitSetModel>{
            "name": "Cash Money Traits",
            "rank": 30,
            "traits": [
                new GameText("Shop_prices_of_Equipment_scales_up_30%_slower"),
                new GameText("Shop_prices_of_enhancers_scales_up_40%_slower"),
                new GameText("Shop_prices_of_RNG_items_scale_up_15%_slower")
            ]
        }),
        new DungeonTraitSetBase(6, <DungeonTraitSetModel>{
            "name": "ChOiIiCe Traits",
            "rank": 35,
            "traits": [
                new GameText("RNG_items_from_shops_sometimes_have_+1_choices"),
                new GameText("RNG_items_from_anywhere_but_shops_sometimes_have_+1_choices"),
                new GameText("Higher_rarity_RNG_items,_aka_green_or_better,_are_25%_more_likely")
            ]
        }),
        new DungeonTraitSetBase(7, <DungeonTraitSetModel>{
            "name": "Royale Traits",
            "rank": 40,
            "traits": [
                new GameText("100%_chance_to_start_each_dungeon_with_1_purple_RNG_item_of_4_choices."),
                new GameText("Start_each_dungeon_with_2_green,_2_grey,_and_2_blue_RNG_item")
            ]
        }),
        new DungeonTraitSetBase(8, <DungeonTraitSetModel>{
            "name": "Endothelium Traits",
            "rank": 50,
            "traits": [
                new GameText("Max_HP_is_2,_mobs_deal_1_dmg,_but_you_start_with_5_Blue_RNG_items."),
                new GameText("Buying_RNG_items_from_shop_gives_2_instead_of_1,_but_only_40%_of_the_time."),
                new GameText("Max_MP_is_1._Also_+150%_basic_attack_spd_and_start_with_1_purple_RNG_item_of_4_choices"),
                new GameText("Each_RNG_item_gives_+1%_Dungeon_Credits_(Other_Endothelium_Traits_give_this_bonus_too!)")
            ]
        })    
]
}
