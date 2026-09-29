import { DungeonFlurboShopModel } from '../model/dungeonFlurboShopModel';
import { GameText } from '../model/gameText';

export class DungeonFlurboShopBase { constructor(public index: number, public data: DungeonFlurboShopModel) { } }



export const initDungeonFlurboShopRepo = () => {
    return [    
        new DungeonFlurboShopBase(0, <DungeonFlurboShopModel>{
            "intId": new GameText("Key0"),
            "cost": 50,
            "noPurchases": 0,
            "displayName": new GameText("Mini_Keychain"),
            "description": new GameText("Gives_you_a_random_Tier_1_Keychain,_equipped_in_the_Specials_tab._Click_the_arrow_below_your_equipment!")
        }),
        new DungeonFlurboShopBase(1, <DungeonFlurboShopModel>{
            "intId": new GameText("Key1"),
            "cost": 500,
            "noPurchases": 0,
            "displayName": new GameText("Average_Keychain"),
            "description": new GameText("Gives_you_a_random_Tier_2_Keychain._The_balloon_animal_keychain_is_my_favorite!")
        }),
        new DungeonFlurboShopBase(2, <DungeonFlurboShopModel>{
            "intId": new GameText("Key2"),
            "cost": 3000,
            "noPurchases": 0,
            "displayName": new GameText("Deluxe_Keychain"),
            "description": new GameText("Gives_you_a_random_Tier_3_Keychain._Good_luck,_hope_you_get_the_one_you_want!")
        }),
        new DungeonFlurboShopBase(3, <DungeonFlurboShopModel>{
            "intId": new GameText("Key3"),
            "cost": 1000000,
            "noPurchases": 0,
            "displayName": new GameText("No_Keychain"),
            "description": new GameText("There's_nothing_here,_and_won't_be_for_many_many_months._Don't_buy_this,_you'll_get_no_keychain!")
        }),
        new DungeonFlurboShopBase(4, <DungeonFlurboShopModel>{
            "intId": new GameText("TalentBook1"),
            "cost": 15,
            "noPurchases": 0,
            "displayName": new GameText("Supersource_Talent"),
            "description": new GameText("Gives_you_this_star_talent_book_with_random_Max_Lv_between_1_and_100.")
        }),
        new DungeonFlurboShopBase(5, <DungeonFlurboShopModel>{
            "intId": new GameText("TalentBook1"),
            "cost": 50,
            "noPurchases": 1,
            "displayName": new GameText("Dungeonic_Damage|Talent"),
            "description": new GameText("Gives_you_this_star_talent_book_with_random_Max_Lv_between_1_and_100.")
        }),
        new DungeonFlurboShopBase(6, <DungeonFlurboShopModel>{
            "intId": new GameText("TalentBook1"),
            "cost": 80,
            "noPurchases": 1,
            "displayName": new GameText("Milkyway_Candies|Talent"),
            "description": new GameText("Gives_you_this_star_talent_book_with_random_Max_Lv_between_1_and_100.")
        }),
        new DungeonFlurboShopBase(7, <DungeonFlurboShopModel>{
            "intId": new GameText("TalentBook1"),
            "cost": 200,
            "noPurchases": 1,
            "displayName": new GameText("Action_Frenzy|Talent"),
            "description": new GameText("Gives_you_this_star_talent_book_with_random_Max_Lv_between_1_and_100.")
        }),
        new DungeonFlurboShopBase(8, <DungeonFlurboShopModel>{
            "intId": new GameText("TalentBook1"),
            "cost": 400,
            "noPurchases": 1,
            "displayName": new GameText("Mega_Crit_Talent"),
            "description": new GameText("Gives_you_this_star_talent_book_with_random_Max_Lv_between_1_and_100.")
        }),
        new DungeonFlurboShopBase(9, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentPendant19"),
            "cost": 30,
            "noPurchases": 0,
            "displayName": new GameText("Cedar_Pendant"),
            "description": new GameText("This_pendant_requires_Class_lv._20_to_equip,_and_provides_good_accuracy.")
        }),
        new DungeonFlurboShopBase(10, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentPendant20"),
            "cost": 125,
            "noPurchases": 1,
            "displayName": new GameText("Fishhead_Pendant"),
            "description": new GameText("This_pendant_requires_Class_lv._40_to_equip,_and_draws_in_fish_like_no_other.")
        }),
        new DungeonFlurboShopBase(11, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentPendant21"),
            "cost": 600,
            "noPurchases": 1,
            "displayName": new GameText("Deathly_Cluster|Pendant"),
            "description": new GameText("This_pendant_requires_Class_lv._80_to_equip,_and_it_reeks_of_both_life_and_death.")
        }),
        new DungeonFlurboShopBase(12, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentPendant22"),
            "cost": 2500,
            "noPurchases": 1,
            "displayName": new GameText("Hallowed_Tail|Pendant"),
            "description": new GameText("This_pendant_requires_Class_lv._110_to_equip,_and_monsters_nearby_shudder_at_the_sight_of_it.")
        }),
        new DungeonFlurboShopBase(13, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentPendant23"),
            "cost": 12500,
            "noPurchases": 1,
            "displayName": new GameText("Persephone's|Bouquet"),
            "description": new GameText("This_pendant_requires_Class_lv._140_to_equip,_and_makes_you_at_one_with_nature_and_all_its_splendor.")
        }),
        new DungeonFlurboShopBase(14, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentRings21"),
            "cost": 20,
            "noPurchases": 0,
            "displayName": new GameText("Elf_Twist_Ring"),
            "description": new GameText("This_ring_requires_Class_Lv._15_to_equip,_and_provides_good_defence.")
        }),
        new DungeonFlurboShopBase(15, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentRings20"),
            "cost": 80,
            "noPurchases": 1,
            "displayName": new GameText("Rex_Ring"),
            "description": new GameText("This_ring_requires_Class_Lv._40_to_equip,_and_boosts_skill_efficiency.")
        }),
        new DungeonFlurboShopBase(16, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentRings19"),
            "cost": 400,
            "noPurchases": 1,
            "displayName": new GameText("Bejeweled_Ring"),
            "description": new GameText("This_ring_requires_Class_Lv._70_to_equip,_and_gives_bonus_experience.")
        }),
        new DungeonFlurboShopBase(17, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentRings22"),
            "cost": 2000,
            "noPurchases": 1,
            "displayName": new GameText("Tenacity_Ring"),
            "description": new GameText("This_ring_requires_Class_Lv._120_to_equip,_and_has_great_damage_stats.")
        }),
        new DungeonFlurboShopBase(18, <DungeonFlurboShopModel>{
            "intId": new GameText("EquipmentRings18"),
            "cost": 10000,
            "noPurchases": 1,
            "displayName": new GameText("The_Emperor_King's|Black_Opal"),
            "description": new GameText("This_ring_requires_Class_Lv._150_to_equip,_and_has_the_greatest_stats.")
        })    
]
}
