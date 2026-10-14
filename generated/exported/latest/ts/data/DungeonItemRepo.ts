import { DungeonItemModel } from '../model/dungeonItemModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class DungeonItemBase { constructor(public index: number, public data: DungeonItemModel) { } }



export const initDungeonItemRepo = () => {
    return [    
        new DungeonItemBase(0, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Helping_Heart"),
            "bonus": "maxHp",
            "increment": 0.2,
            "rarity": "Common",
            "description": new GameText("Increases_your_max_HP_by_+{"),
            "levelText": new GameText("Next_Lv:_+{_Max_HP"),
            "baseValue": 3,
            "maxLevel": 10,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(1, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Rusty_Blade"),
            "bonus": "baseDmg2",
            "increment": 0.2,
            "rarity": "Common",
            "description": new GameText("Increases_your_base_damage_by_+{"),
            "levelText": new GameText("Next_Lv:_+{_Base_DMG"),
            "baseValue": 3,
            "maxLevel": 10,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(2, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Mana_Crystal"),
            "bonus": "maxMp",
            "increment": 0.2,
            "rarity": "Common",
            "description": new GameText("Increases_your_max_MP_by_+{"),
            "levelText": new GameText("Next_Lv:_+{_Max_MP"),
            "baseValue": 2,
            "maxLevel": 10,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(3, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 2.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Sandulls"),
            "bonus": "MoveSpeed",
            "increment": 0.1,
            "rarity": "Common",
            "description": new GameText("Increases_your_Move_Speed_by_+{%"),
            "levelText": new GameText("Next_Lv:_+{%_Move_speed"),
            "baseValue": 2.5,
            "maxLevel": 10,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(4, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Pan_Lid"),
            "bonus": "BlockChance",
            "increment": 0.1,
            "rarity": "Common",
            "description": new GameText("Increases_your_Block_Chance_by_+{%._I_Guess_pan_lids_are_effective_shields!"),
            "levelText": new GameText("Next_Lv:_+{%_Block_chance"),
            "baseValue": 3,
            "maxLevel": 10,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(5, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Rabbit_Paw"),
            "bonus": "DropRarity",
            "increment": 0.2,
            "rarity": "Common",
            "description": new GameText("Increases_your_Drop_Rate_by_+{%"),
            "levelText": new GameText("Next_Lv:_+{%_Drop_rate"),
            "baseValue": 5,
            "maxLevel": 8,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(6, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 14,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Tax_Ledger"),
            "bonus": "monsterCash",
            "increment": 1,
            "rarity": "Common",
            "description": new GameText("Monsters_drop_+{%_more_Cash_to_spend_at_NPC_shop."),
            "levelText": new GameText("Next_Lv:_+{%_Cash_dropped"),
            "baseValue": 14,
            "maxLevel": 8,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(7, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Big_Ol_Belly"),
            "bonus": "foodEff",
            "increment": 1.5,
            "rarity": "Common",
            "description": new GameText("Food_heals_is_+{%_more_effective,_and_immediately_drops_2_food_items!"),
            "levelText": new GameText("Next_Lv:_+{%_Food_effect"),
            "baseValue": 20,
            "maxLevel": 10,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(8, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Decaf_Latte"),
            "bonus": "skillSpd",
            "increment": 2,
            "rarity": "Common",
            "description": new GameText("Skilling_speed_is_+{%_faster._Things_like_mining,_fishing,_and_other_skill_actions."),
            "levelText": new GameText("Next_Lv:_+{%_Skill_speed"),
            "baseValue": 25,
            "maxLevel": 8,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(9, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Sharp_Eye"),
            "bonus": "critChance",
            "increment": 0.5,
            "rarity": "Common",
            "description": new GameText("Increases_critical_hit_chance_by_+{%._Critical_hits_are_epic!"),
            "levelText": new GameText("Next_Lv:_+{%_Crit_chance"),
            "baseValue": 3,
            "maxLevel": 6,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(10, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Unbalanced_Scale"),
            "bonus": "sellPrice",
            "increment": 2,
            "rarity": "Common",
            "description": new GameText("All_items_you_can_sell_are_worth_+{%_more._Bruh,_that's_so_money!"),
            "levelText": new GameText("Next_Lv:_+{%_sell_price"),
            "baseValue": 20,
            "maxLevel": 7,
            "unlockAchievement": new GameText("5 'hunned Copper"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(11, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 15,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Sugar_Rush"),
            "bonus": "attackSpd",
            "increment": 1,
            "rarity": "Common",
            "description": new GameText("Increases_regular_attack_speed_by_+{%._Pow_pow_pow!"),
            "levelText": new GameText("Next_Lv:_+{%_attack_speed"),
            "baseValue": 15,
            "maxLevel": 7,
            "unlockAchievement": new GameText("1.5 Ki'log'grams"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(12, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Handy_Icepick"),
            "bonus": "multiHit",
            "increment": 2,
            "rarity": "Common",
            "description": new GameText("Regular_attacks_have_a_+{%_chance_to_hit_an_additional_line_of_damage."),
            "levelText": new GameText("Next_Lv:_+{%_extra_hit_chance"),
            "baseValue": 25,
            "maxLevel": 8,
            "unlockAchievement": new GameText("Copper Quipment"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(13, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Stardew_Drop"),
            "bonus": "fullMpDmg",
            "increment": 2,
            "rarity": "Common",
            "description": new GameText("Increase_damage_by_+{%_if_MP_is_full._FULL,_remember."),
            "levelText": new GameText("Next_Lv:_+{%_damage_boost"),
            "baseValue": 50,
            "maxLevel": 10,
            "unlockAchievement": new GameText("Rat-a-tat-tat"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(14, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 40,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Grey_Grumblo"),
            "bonus": "allGreyDmg",
            "increment": 2,
            "rarity": "Common",
            "description": new GameText("Increases_damage_by_+{%_if_all_RNG_items_you've_selected_are_Grey_Rarity"),
            "levelText": new GameText("Next_Lv:_+{%_damage_boost"),
            "baseValue": 40,
            "maxLevel": 10,
            "unlockAchievement": new GameText("Naked and Unafraid"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(15, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.02,
                "base": 0.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Muscle_Memory"),
            "bonus": "skillingDmg",
            "increment": 0.02,
            "rarity": "Common",
            "description": new GameText("Each_skilling_action_you_perform_increases_damage_by_+{%_up_to_+50%"),
            "levelText": new GameText("Next_Lv:_+{%_dmg_per_action"),
            "baseValue": 0.5,
            "maxLevel": 10,
            "unlockAchievement": new GameText("20 Bundles of Jungle"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(16, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Boss_Skull"),
            "bonus": "bossDmg",
            "increment": 3,
            "rarity": "Common",
            "description": new GameText("Increases_boss_damage_by_+{%"),
            "levelText": new GameText("Next_Lv:_+{%_Boss_Damage"),
            "baseValue": 20,
            "maxLevel": 8,
            "unlockAchievement": new GameText("Shut it Poochy"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(17, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Golden_Dice"),
            "bonus": "diceMoney",
            "increment": 5,
            "rarity": "Common",
            "description": new GameText("Gives_you_a_chance_to_get_an_additional_Loot_Dice_based_on_how_much_Cash_you_have_at_the_end."),
            "levelText": new GameText("Next_Lv:_+{%_extra_dice_chance_based_on_Cash."),
            "baseValue": 10,
            "maxLevel": 5,
            "unlockAchievement": new GameText("2 Tons of Iron"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(18, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Plump_Dice"),
            "bonus": "diceHP",
            "increment": 5,
            "rarity": "Common",
            "description": new GameText("Gives_you_a_chance_to_get_an_additional_Loot_Dice_based_on_how_much_HP_you_have_at_the_end."),
            "levelText": new GameText("Next_Lv:_+{%_extra_dice_chance_based_on_HP."),
            "baseValue": 10,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Croakin' Froge"),
            "unlockWorld": "Frostbite Tundra"
        }),
        new DungeonItemBase(19, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Recycler"),
            "bonus": "nothing",
            "increment": 0.5,
            "rarity": "Common",
            "description": new GameText("Drops_a_new_RNG_item_to_pick_up._{%_chance_to_drop_an_additional_RNG_item."),
            "levelText": new GameText("Next_Lv:_+{%_chance_for_extra_item"),
            "baseValue": 5,
            "maxLevel": 30,
            "unlockAchievement": new GameText("Specializational!"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(20, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Sucker_Punch"),
            "bonus": "critDmg",
            "increment": 3,
            "rarity": "Uncommon",
            "description": new GameText("Increases_Critical_Damage_by_+{%"),
            "levelText": new GameText("Next_Lv:_+{%_Crit_Dmg"),
            "baseValue": 30,
            "maxLevel": 5,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(21, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 13,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Thorny_Rose"),
            "bonus": "maxHp",
            "increment": 1,
            "rarity": "Uncommon",
            "description": new GameText("+{_Max_HP,_but_take_6_damage._This_can_be_lethal,_watch_out!"),
            "levelText": new GameText("Next_Lv:_+{_max_HP"),
            "baseValue": 13,
            "maxLevel": 5,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(22, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Battery"),
            "bonus": "abilityCD",
            "increment": 1,
            "rarity": "Uncommon",
            "description": new GameText("Attack_abilities_cooldown_+{%_faster."),
            "levelText": new GameText("Next_Lv:_+{%_cooldown_reduction."),
            "baseValue": 25,
            "maxLevel": 5,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(23, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 15,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Liars_Craps"),
            "bonus": "DRandHP",
            "increment": 1,
            "rarity": "Uncommon",
            "description": new GameText("+{%_drop_rate,_-{%_Max_HP."),
            "levelText": new GameText("Next_Lv:_+{%_DR,_-{%_Max_HP"),
            "baseValue": 15,
            "maxLevel": 5,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(24, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Blood_Vial"),
            "bonus": "hpMissingDmg",
            "increment": 2,
            "rarity": "Uncommon",
            "description": new GameText("+2%_Dmg_every_1%_HP_missing,_up_to_{%._Having_more_of_this_item_only_increases_max_cap."),
            "levelText": new GameText("Next_Lv:_+{%_Max_Cap"),
            "baseValue": 30,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Colosseum Contender"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(25, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Fashion_Sense"),
            "bonus": "rareEquips",
            "increment": 2,
            "rarity": "Uncommon",
            "description": new GameText("Equipment_drops_being_of_a_higher_rarity_will_happen_+{%_more_often."),
            "levelText": new GameText("Next_Lv:_+{%_rare_equip_chance"),
            "baseValue": 25,
            "maxLevel": 8,
            "unlockAchievement": new GameText("Careful, it's Sharp!"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(26, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 30,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Can_of_Varnish"),
            "bonus": "baseDmgPLUS",
            "increment": 2,
            "rarity": "Uncommon",
            "description": new GameText("Rusty_Blades_gives_+{%_more_base_DMG._Also_comes_with_1_Rusty_Blade,_what_a_deal!"),
            "levelText": new GameText("Next_Lv:_+{%_higher_dmg_bonus_from_Rusty_Blades"),
            "baseValue": 30,
            "maxLevel": 6,
            "unlockAchievement": new GameText("Bigtime Bloacher"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(27, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Spare_Change"),
            "bonus": "cashFloor",
            "increment": 5,
            "rarity": "Uncommon",
            "description": new GameText("Every_30_seconds,_if_you're_standing_still,_you'll_notice_some_cash_on_the_floor!"),
            "levelText": new GameText("Next_Lv:_+{%_Cash_Found"),
            "baseValue": 50,
            "maxLevel": 6,
            "unlockAchievement": new GameText("Wode Together"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(28, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Sneaky_Cap"),
            "bonus": "sneakCR",
            "increment": 0.1,
            "rarity": "Uncommon",
            "description": new GameText("For_every_minute_you_go_undamaged,_+{%_crit_chance,_up_to_+30%."),
            "levelText": new GameText("Next_Lv:_+{%_crit_chance_per_minute"),
            "baseValue": 10,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Well Learned"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(29, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Ninja_Smoke"),
            "bonus": "invuln",
            "increment": 0.1,
            "rarity": "Uncommon",
            "description": new GameText("+{_sec_of_invincibility_time_whenever_you_get_hit."),
            "levelText": new GameText("Next_Lv:_+{_seconds"),
            "baseValue": 2,
            "maxLevel": 10,
            "unlockAchievement": new GameText("Hammer Bub"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(30, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 6,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Tortoise_Shell"),
            "bonus": "blockStack",
            "increment": 0.2,
            "rarity": "Uncommon",
            "description": new GameText("Each_time_you_get_hit,_+0.3%_block_chance,_up_to_a_max_of_+{%"),
            "levelText": new GameText("Next_Lv:_+{%_max_cap"),
            "baseValue": 6,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Jellyfish Jelly"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(31, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Vampire_Fangs"),
            "bonus": "healKill",
            "increment": 2.5,
            "rarity": "Uncommon",
            "description": new GameText("Whenever_you_kill_a_monster,_{%_chance_to_heal_+1_HP."),
            "levelText": new GameText("Next_Lv:_{%_chance_to_heal_on_kill"),
            "baseValue": 50,
            "maxLevel": 8,
            "unlockAchievement": new GameText("Right to Bear Iron"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(32, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.05,
                "base": 0.6,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Dead_Book"),
            "bonus": "dmgCritSpdU",
            "increment": 0.05,
            "rarity": "Rare",
            "description": new GameText("+{%_Dmg_and_Crit_chance_for_each_monster_type_you_defeat,_even_before_getting_this."),
            "levelText": new GameText("Next_Lv:_+{%_Dmg_and_Crit_chance."),
            "baseValue": 0.6,
            "maxLevel": 5,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(33, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Armadillo"),
            "bonus": "hpDmgArma",
            "increment": 0.1,
            "rarity": "Rare",
            "description": new GameText("+{_base_damage_for_every_10_Max_HP_you_have._Also_gives_2_Helping_Hearts,_because_he_loves_u!"),
            "levelText": new GameText("Next_Lv:_+{_Base_DMG_per_10_Max_HP."),
            "baseValue": 3,
            "maxLevel": 5,
            "unlockAchievement": undefined,
            "unlockWorld": undefined
        }),
        new DungeonItemBase(34, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 120,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Spiky_Spine"),
            "bonus": "retaliate",
            "increment": 5,
            "rarity": "Rare",
            "description": new GameText("Whenever_you_get_hit,_deal_{%_damage_to_that_monster._If_you_block,_deal_a_critical_hit."),
            "levelText": new GameText("Next_Lv:_+{%_retaliation_dmg"),
            "baseValue": 120,
            "maxLevel": 6,
            "unlockAchievement": new GameText("Blunder Skull"),
            "unlockWorld": "Frostbite Tundra"
        }),
        new DungeonItemBase(35, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 6,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Single_Cut"),
            "bonus": "dmgTakenU",
            "increment": 0.2,
            "rarity": "Rare",
            "description": new GameText("Take_10_dmg,_and_gain_+{%_dmg._Also,_90%_chance_this_item_will_drop_on_the_floor_again."),
            "levelText": new GameText("Next_Lv:_+{%_damage."),
            "baseValue": 6,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Vial Noob"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(36, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("RNG_Voucher"),
            "bonus": "enhanceSellRNG",
            "increment": 1,
            "rarity": "Rare",
            "description": new GameText("Selling_any_enhancer_has_a_{%_chance_to_drop_an_RNG_item_of_1_choice."),
            "levelText": new GameText("Next_Lv:_+{%_chance"),
            "baseValue": 10,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Souped Up Salts"),
            "unlockWorld": "Frostbite Tundra"
        }),
        new DungeonItemBase(37, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 1.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Prepaid_Debit_Card"),
            "bonus": "_",
            "increment": 0.1,
            "rarity": "Rare",
            "description": new GameText("Auto_purchases_4_of_each_equipment,_free_of_charge._Also_multiplies_current_cash_by_{x"),
            "levelText": new GameText("Next_Lv:_{x_Money_Multiplier"),
            "baseValue": 1.5,
            "maxLevel": 4,
            "unlockAchievement": new GameText("Michelin Ranked"),
            "unlockWorld": "Hyperion Nebula"
        }),
        new DungeonItemBase(38, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Super_Soda"),
            "bonus": "atkManaRegen",
            "increment": 0.2,
            "rarity": "Rare",
            "description": new GameText("Basic_attack_hits_regen_{%_mana._Also_comes_with_1_sugar_rush,_so_you_can_pop_pop_pop!"),
            "levelText": new GameText("Next_Lv:_+{%_mana_regen."),
            "baseValue": 5,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Milky Wayfarer"),
            "unlockWorld": "Hyperion Nebula"
        }),
        new DungeonItemBase(39, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.6,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("3_of_a_Kind"),
            "bonus": "_",
            "increment": 0.6,
            "rarity": "Rare",
            "description": new GameText("For_every_RNG_item_you_have_3_or_more_of,_get_+1_more_of_that_item!"),
            "levelText": new GameText("Next_Lv:_+{%_chance_for_+2_more"),
            "baseValue": 5,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Good Plate"),
            "unlockWorld": "Hyperion Nebula"
        }),
        new DungeonItemBase(40, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 20,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Angelite"),
            "bonus": "reviveU",
            "increment": 1,
            "rarity": "Epic",
            "description": new GameText("If_you_die,_use_up_this_item_and_revive_instantly_without_losing_2_RNG_items._Also_+{%_drop_Rate."),
            "levelText": new GameText("Next_Lv:_+{%_drop_rate."),
            "baseValue": 20,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Smirky Souls"),
            "unlockWorld": "Frostbite Tundra"
        }),
        new DungeonItemBase(41, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 18.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Genesis_Sphere"),
            "bonus": "greyGenesisU",
            "increment": 0.3,
            "rarity": "Epic",
            "description": new GameText("Choosing_a_Grey_rarity_RNG_item_has_a_{%_chance_to_drop_a_new_grey_RNG_item,_up_to_60%"),
            "levelText": new GameText("Next_Lv:_+{%_chance_for_genesis."),
            "baseValue": 18.5,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Good Times Roll"),
            "unlockWorld": "Frostbite Tundra"
        }),
        new DungeonItemBase(42, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Shattered_Mirror"),
            "bonus": "doubleAbility",
            "increment": 1,
            "rarity": "Epic",
            "description": new GameText("Whenever_you_cast_an_attack_ability,_{%_chance_to_cast_it_again_shorty_after_for_no_mana_cost."),
            "levelText": new GameText("Next_Lv:_+{%_recast_chance"),
            "baseValue": 25,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Efaunt Trumped"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(43, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Transmogrifier_Box"),
            "bonus": "Nothing",
            "increment": 1,
            "rarity": "Epic",
            "description": new GameText("Lose_all_Grey_RNG_items_that_you_have_just_1_of,_and_get_a_new_one_for_each_one_you_lost."),
            "levelText": new GameText("Next_Lv:_+{_more_ZAP!"),
            "baseValue": 1,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Vial Connoisseur"),
            "unlockWorld": "Yum-Yum Desert"
        }),
        new DungeonItemBase(44, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 10,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Coin_Flip"),
            "bonus": "_",
            "increment": 5,
            "rarity": "Epic",
            "description": new GameText("Heads_you_get_an_Orange_RNG_item_if_you_have_none,_tails_you_get_4_grey_RNG_items."),
            "levelText": new GameText("Next_Lv:_+{_flippy_wippy_boo."),
            "baseValue": 10,
            "maxLevel": 5,
            "unlockAchievement": new GameText("Mutant Massacrer"),
            "unlockWorld": "Hyperion Nebula"
        }),
        new DungeonItemBase(45, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 600,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Horn_of_the_Foal"),
            "bonus": "critGodU",
            "increment": 15,
            "rarity": "Legendary",
            "description": new GameText("+15%_Crit_Chance,_+{%_Crit_Dmg,_and_-60%_max_HP._Oh,_and_Non_Crits_deal_no_damage."),
            "levelText": new GameText("Next_Lv:_+{%_crit_dmg,_all_else_equal."),
            "baseValue": 600,
            "maxLevel": 10,
            "unlockAchievement": new GameText("House Flipper"),
            "unlockWorld": "Blunder Hills"
        }),
        new DungeonItemBase(46, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 500,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Stone_of_the_Bulwark"),
            "bonus": "defGodU",
            "increment": 10,
            "rarity": "Legendary",
            "description": new GameText("-85%_attack_speed_and_mana_regen._+30%_Block_chance_and_+{%_damage."),
            "levelText": new GameText("Next_Lv:_+{%_damage,_all_else_equal."),
            "baseValue": 500,
            "maxLevel": 10,
            "unlockAchievement": new GameText("I Sawed..."),
            "unlockWorld": "Frostbite Tundra"
        }),
        new DungeonItemBase(47, <DungeonItemModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            },
            "name": new GameText("Triad_of_Manafine"),
            "bonus": "manaGodU",
            "increment": 0.1,
            "rarity": "Legendary",
            "description": new GameText("+100%_Max_Mana,_+120%_Atk_cooldown_spd._+{%_Mana_regen_every_hit,_but_no_more_passive_regen."),
            "levelText": new GameText("Next_Lv:_+{%_mana_regen_per_hit."),
            "baseValue": 2,
            "maxLevel": 10,
            "unlockAchievement": new GameText("Matrix Wickermen"),
            "unlockWorld": "Hyperion Nebula"
        })    
]
}
