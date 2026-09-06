import { BribeModel } from '../model/bribeModel';
import { GameText } from '../model/gameText';

export class BribeBase { constructor(public index: number, public data: BribeModel) { } }



export const initBribeRepo = () => {
    return [    
        new BribeBase(0, <BribeModel>{
            "name": new GameText("Insider_Trading"),
            "desc": new GameText("All_stamps_cost_5%_less_coins_to_upgrade."),
            "cost": 750,
            "type": new GameText("pigbank"),
            "intName": new GameText("StampCostPct"),
            "amount": new GameText("8")
        }),
        new BribeBase(1, <BribeModel>{
            "name": new GameText("Tracking_Chips"),
            "desc": new GameText("Stamps_drop_+15%_more_often_from_monsters_and_resources_that_drop_stamps."),
            "cost": 1800,
            "type": new GameText("pigbank"),
            "intName": new GameText("StampDrop"),
            "amount": new GameText("15")
        }),
        new BribeBase(2, <BribeModel>{
            "name": new GameText("Mandatory_Fire_Sale"),
            "desc": new GameText("All_shop_items_cost_7%_less_coins."),
            "cost": 3200,
            "type": new GameText("shops"),
            "intName": new GameText("ShopCostPct"),
            "amount": new GameText("7")
        }),
        new BribeBase(3, <BribeModel>{
            "name": new GameText("Sleeping_on_the_Job"),
            "desc": new GameText("Boosts_fighting_AFK_Gains_Rate_by_+5%"),
            "cost": 6000,
            "type": new GameText("pigbank"),
            "intName": new GameText("FightAfkRate"),
            "amount": new GameText("5")
        }),
        new BribeBase(4, <BribeModel>{
            "name": new GameText("Artificial_Demand"),
            "desc": new GameText("Items_sell_to_shops_for_+10%_more_than_their_normal_value."),
            "cost": 9000,
            "type": new GameText("shops"),
            "intName": new GameText("ShopSellPct"),
            "amount": new GameText("10")
        }),
        new BribeBase(5, <BribeModel>{
            "name": new GameText("The_Art_of_the_Deal"),
            "desc": new GameText("Unlocks_the_next_set_of_7_Bribes_to_be_purchased."),
            "cost": 15000,
            "type": new GameText("pigbank"),
            "intName": new GameText("BribeExpansion"),
            "amount": new GameText("6&7")
        }),
        new BribeBase(6, <BribeModel>{
            "name": new GameText("Overstock_Regulations"),
            "desc": new GameText("Item_Quantity_in_all_shops_increased_by_+20%._Takes_effect_only_after_Shops_restock."),
            "cost": 20000,
            "type": new GameText("shops"),
            "intName": new GameText("ShopQtyPct"),
            "amount": new GameText("20")
        }),
        new BribeBase(7, <BribeModel>{
            "name": new GameText("Double_Exp_Scheme"),
            "desc": new GameText("Whenever_you_claim_AFK_rewards,_there_is_a_2.2%_chance_to_get_x2_EXP."),
            "cost": 222222,
            "type": new GameText("afk"),
            "intName": new GameText("AfkDoubleEXP"),
            "amount": new GameText("2.2")
        }),
        new BribeBase(8, <BribeModel>{
            "name": new GameText("Tagged_Indicators"),
            "desc": new GameText("Stamps_drop_+20%_more_often._Stacks_with_previous_bribe_of_this_type."),
            "cost": 30000,
            "type": new GameText("pigbank"),
            "intName": new GameText("StampDrop"),
            "amount": new GameText("20")
        }),
        new BribeBase(9, <BribeModel>{
            "name": new GameText("Fossil_Fuel_Legislation"),
            "desc": new GameText("Oil_Barrel_consumption_chance_is_reduced_to_80%_of_the_original_chance."),
            "cost": 55000,
            "type": new GameText("smithing"),
            "intName": new GameText("OilConsume"),
            "amount": new GameText("0.2")
        }),
        new BribeBase(10, <BribeModel>{
            "name": new GameText("Five_Aces_in_the_Deck"),
            "desc": new GameText("Card_drop_rate_boosted_by_1.20x_for_all_areas_of_the_game."),
            "cost": 70000,
            "type": new GameText("afk"),
            "intName": new GameText("CardDropPct"),
            "amount": new GameText("20")
        }),
        new BribeBase(11, <BribeModel>{
            "name": new GameText("Fake_Teleport_Tickets"),
            "desc": new GameText("Get_+2_Map_Teleport_every_24_hours._Caps_at_6,_so_being_gone_for_4_days_only_gives_6_tele."),
            "cost": 99000,
            "type": new GameText("pigbank"),
            "intName": new GameText("FreeTeleport"),
            "amount": new GameText("3")
        }),
        new BribeBase(12, <BribeModel>{
            "name": new GameText("The_Art_of_the_Steal"),
            "desc": new GameText("Unlocks_the_next_set_of_7_Bribes_to_be_purchased."),
            "cost": 200000,
            "type": new GameText("pigbank"),
            "intName": new GameText("BribeExpansion"),
            "amount": new GameText("13&7")
        }),
        new BribeBase(13, <BribeModel>{
            "name": new GameText("Counterfeit_Telepassports"),
            "desc": new GameText("You_now_get_+4_Map_Teleports_every_24_hours,_and_caps_at_12_before_you_need_to_login."),
            "cost": 300000,
            "type": new GameText("pigbank"),
            "intName": new GameText("FreeTeleport2"),
            "amount": new GameText("2")
        }),
        new BribeBase(14, <BribeModel>{
            "name": new GameText("Weighted_Marbles"),
            "desc": new GameText("+10%_arcade_balls_recharge_rate._You'll_be_drowning_in_balls_in_no_time!"),
            "cost": 725000,
            "type": new GameText("world3"),
            "intName": new GameText("ArcadeBallz"),
            "amount": new GameText("10")
        }),
        new BribeBase(15, <BribeModel>{
            "name": new GameText("Changing_the_Code"),
            "desc": new GameText("Unlock_the_2nd_Alchemy_Bubble_slot_for_ALL_players._Don't_go_tellin'_Lava_'bout_this_one..."),
            "cost": 1500000,
            "type": new GameText("pigbank"),
            "intName": new GameText("BubbleSlot"),
            "amount": new GameText("1")
        }),
        new BribeBase(16, <BribeModel>{
            "name": new GameText("Taxidermied_Cog_Pouches"),
            "desc": new GameText("+4_Cog_Inventory_slots."),
            "cost": 750000,
            "type": new GameText("world3"),
            "intName": new GameText("CogInve"),
            "amount": new GameText("4")
        }),
        new BribeBase(17, <BribeModel>{
            "name": new GameText("Guild_VIP_Fraud"),
            "desc": new GameText("Logging_in_each_day_now_contributes_20_GP_to_your_guild,_instead_of_the_normal_10."),
            "cost": 400000,
            "type": new GameText("afk"),
            "intName": new GameText("BonusType"),
            "amount": new GameText("10")
        }),
        new BribeBase(18, <BribeModel>{
            "name": new GameText("Library_Double_Agent"),
            "desc": new GameText("+4_minimum_Lv_for_all_Talent_Books_from_the_library,_so_you_get_more_of_the_goood_stuff."),
            "cost": 9156348,
            "type": new GameText("world3"),
            "intName": new GameText("BonusType"),
            "amount": new GameText("4")
        }),
        new BribeBase(19, <BribeModel>{
            "name": new GameText("The_Art_of_the_Fail"),
            "desc": new GameText("Unlocks_the_next_set_of_7_Bribes_to_be_purchased."),
            "cost": 25000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("BribeExpansion"),
            "amount": new GameText("20&7")
        }),
        new BribeBase(20, <BribeModel>{
            "name": new GameText("Photoshopped_Dmg_Range"),
            "desc": new GameText("Boosts_Total_Damage_by_+2%."),
            "cost": 100000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("TotalDmg"),
            "amount": new GameText("2")
        }),
        new BribeBase(21, <BribeModel>{
            "name": new GameText("Glitched_Acc_Formula"),
            "desc": new GameText("Boosts_Total_Accuracy_by_+2%"),
            "cost": 300000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("TotalAcc"),
            "amount": new GameText("2")
        }),
        new BribeBase(22, <BribeModel>{
            "name": new GameText("Firewalled_Defence"),
            "desc": new GameText("Boosts_Total_Defence_by_+2%"),
            "cost": 700000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("TotalDef"),
            "amount": new GameText("2")
        }),
        new BribeBase(23, <BribeModel>{
            "name": new GameText("Bottomless_Bags"),
            "desc": new GameText("Boosts_Carry_Capacity_by_+5%"),
            "cost": 1200000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("CarryCap"),
            "amount": new GameText("5")
        }),
        new BribeBase(24, <BribeModel>{
            "name": new GameText("AFKeylogging"),
            "desc": new GameText("Boosts_Skill_AFK_Gains_Rate_by_+2%."),
            "cost": 20000000000,
            "type": new GameText("afk"),
            "intName": new GameText("SkillAFK"),
            "amount": new GameText("2")
        }),
        new BribeBase(25, <BribeModel>{
            "name": new GameText("Guild_GP_Hack"),
            "desc": new GameText("Logging_in_each_day_now_contributes_30_GP_to_your_guild,_instead_of_20."),
            "cost": 2500000000,
            "type": new GameText("afk"),
            "intName": new GameText("Guild2"),
            "amount": new GameText("10")
        }),
        new BribeBase(26, <BribeModel>{
            "name": new GameText("The_Art_of_the_Bail"),
            "desc": new GameText("Unlock_the_next_Bribe_Set_from_the_Garbage_Tuna_on_Trash_Island_in_World_2_to_buy."),
            "cost": 99999999,
            "type": new GameText("fish"),
            "intName": new GameText("BribeExpansion"),
            "amount": new GameText("27&7")
        }),
        new BribeBase(27, <BribeModel>{
            "name": new GameText("Random_Garbage"),
            "desc": new GameText("All_random_event_bosses_now_drop_Garbage_Piles_to_give_to_the_Garbage_Tuna."),
            "cost": 8000000000000,
            "type": new GameText("fish"),
            "intName": new GameText("RandoGarbo"),
            "amount": new GameText("1")
        }),
        new BribeBase(28, <BribeModel>{
            "name": new GameText("Godlier_Creation"),
            "desc": new GameText("The_Godly_Creation_talent_now_gives_up_to_+12_Stat_bonus,_instead_of_up_to_+4"),
            "cost": 12121212121212,
            "type": new GameText("smithing"),
            "intName": new GameText("GodlyCreation"),
            "amount": new GameText("1")
        }),
        new BribeBase(29, <BribeModel>{
            "name": new GameText("Fishermaster"),
            "desc": new GameText("+25%_Fishing_EXP,_and_+15%_Fishing_Efficiency,_now_and_forever."),
            "cost": 251500000000,
            "type": new GameText("fish"),
            "intName": new GameText("FishingStats"),
            "amount": new GameText("1")
        }),
        new BribeBase(30, <BribeModel>{
            "name": new GameText("Muscles_on_Muscles"),
            "desc": new GameText("Boosts_Total_Damage_by_+2%"),
            "cost": 20000000000000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("TotalDmgB"),
            "amount": new GameText("2")
        }),
        new BribeBase(31, <BribeModel>{
            "name": new GameText("Bottle_Service"),
            "desc": new GameText("Bottles,_used_to_buy_maps_to_new_islands,_wash_up_at_the_docks_+10%_more_often."),
            "cost": 40000000000000,
            "type": new GameText("fish"),
            "intName": new GameText("BottleMore"),
            "amount": new GameText("10")
        }),
        new BribeBase(32, <BribeModel>{
            "name": new GameText("Star_Scraper"),
            "desc": new GameText("Get_+33_Star_Talent_points,_right_now,_for_all_characters,_no_questions_asked."),
            "cost": 3300000000000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("StarTalz"),
            "amount": new GameText("33")
        }),
        new BribeBase(33, <BribeModel>{
            "name": new GameText("The_Art_of_the_Grail"),
            "desc": new GameText("You_must_unlock_the_next_Bribe_set_from_the_Jade_Emporium_in_World_6_to_buy_this."),
            "cost": 99999999,
            "type": new GameText("pigbank"),
            "intName": new GameText("BribeExpansion"),
            "amount": new GameText("34&7")
        }),
        new BribeBase(34, <BribeModel>{
            "name": new GameText("Artifact_Pilfering"),
            "desc": new GameText("Boosts_Artifact_find_chance_by_a_pleasantly_large_+20%"),
            "cost": 300000000000000000,
            "type": new GameText("world5"),
            "intName": new GameText("New1"),
            "amount": new GameText("20")
        }),
        new BribeBase(35, <BribeModel>{
            "name": new GameText("Forge_Cap_Smuggling"),
            "desc": new GameText("Boosts_Forge_Capacity_by_a_smoking_hot_1.30x"),
            "cost": 4400000000000000000,
            "type": new GameText("smithing"),
            "intName": new GameText("New2"),
            "amount": new GameText("30")
        }),
        new BribeBase(36, <BribeModel>{
            "name": new GameText("Gold_from_Lead"),
            "desc": new GameText("Boosts_all_Golden_Food_bonuses_by_+10%"),
            "cost": 71000000000000000000,
            "type": new GameText("pigbank"),
            "intName": new GameText("New3"),
            "amount": new GameText("10")
        }),
        new BribeBase(37, <BribeModel>{
            "name": new GameText("Nugget_Fabrication"),
            "desc": new GameText("Boosts_the_rate_at_which_the_Shovel_generates_Nuggets_in_Gaming_by_+20%"),
            "cost": 350000000000000000000,
            "type": new GameText("world5"),
            "intName": new GameText("New4"),
            "amount": new GameText("20")
        }),
        new BribeBase(38, <BribeModel>{
            "name": new GameText("Divine_PTS_Miscounting"),
            "desc": new GameText("Boosts_Divinity_PTS_gain_rate_by_+30%"),
            "cost": 5000000000000000000000,
            "type": new GameText("world5"),
            "intName": new GameText("New5"),
            "amount": new GameText("30")
        }),
        new BribeBase(39, <BribeModel>{
            "name": new GameText("Loot_Table_Tampering"),
            "desc": new GameText("All_items_from_Random_Event_Bosses_are_1.20x_more_likely_to_drop_than_before."),
            "cost": 99999999999999991611392,
            "type": new GameText("pigbank"),
            "intName": new GameText("New6"),
            "amount": new GameText("20")
        }),
        new BribeBase(40, <BribeModel>{
            "name": new GameText("The_Art_of_the_Flail"),
            "desc": new GameText("Look_buddy,_I_ain't_got_no_more_bribes,_maybe_an_associate_of_mine_will_sort_it_out_later..."),
            "cost": 99999999,
            "type": new GameText("pigbank"),
            "intName": new GameText("BribeExpansion"),
            "amount": new GameText("41&0")
        })    
]
}
