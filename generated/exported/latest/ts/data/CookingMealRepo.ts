import { CookingMealModel } from '../model/cookingMealModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CookingMealBase { constructor(public index: number, public data: CookingMealModel) { } }



export const initCookingMealRepo = () => {
    return [    
        new CookingMealBase(0, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Turkey_of_Thank"),
            "cookingReq": 10,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Total_Damage"),
            "description": new GameText("Do_I_smell_gratitude?_Oh,_no,_that's_colonialization..."),
            "bonusKey": new GameText("TotDmg")
        }),
        new CookingMealBase(1, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Egg"),
            "cookingReq": 15,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Meal_Cooking_Speed"),
            "description": new GameText("It's_just_an_egg."),
            "bonusKey": new GameText("Mcook")
        }),
        new CookingMealBase(2, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Salad"),
            "cookingReq": 25,
            "bonusQty": 3,
            "bonusText": new GameText("+{%_Cash_from_Monsters"),
            "description": new GameText("Yea_uhm,_could_I_get_a_burger,_but_hold_the_meat_and_buns?"),
            "bonusKey": new GameText("Cash")
        }),
        new CookingMealBase(3, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Pie"),
            "cookingReq": 40,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Recipe_Cooking_Spd"),
            "description": new GameText("Cartoon_characters_with_a_fear_of_levitation_HATE_the_smell_of_this!"),
            "bonusKey": new GameText("Rcook")
        }),
        new CookingMealBase(4, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Frenk_Fries"),
            "cookingReq": 60,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_New_Mob_Breed_Odds"),
            "description": new GameText("You're_breeding_Mobs_in_outer_space,_don't_be_shocked_that_there's_no_France!"),
            "bonusKey": new GameText("Npet")
        }),
        new CookingMealBase(5, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Spaghetti"),
            "cookingReq": 90,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_Breeding_EXP"),
            "description": new GameText("Your_mom_made_this._It's_her_spaghetti."),
            "bonusKey": new GameText("BrExp")
        }),
        new CookingMealBase(6, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Corn"),
            "cookingReq": 125,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Skill_Efficiency"),
            "description": new GameText("To_think_the_government_is_subsidizing_this..._its_bonus_is_terrible!!!"),
            "bonusKey": new GameText("Seff")
        }),
        new CookingMealBase(7, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Garlic_Bread"),
            "cookingReq": 175,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_VIP_Library_PTS"),
            "description": new GameText("The_letter_H_ain't_lookin'_so_good_after_eating_a_few_of_these..."),
            "bonusKey": new GameText("VIP")
        }),
        new CookingMealBase(8, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Garlicles_Bread"),
            "cookingReq": 250,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Lab_EXP"),
            "description": new GameText("Many_revolutions_in_the_world_originate_from_an_increase_in_the_price_of_bread"),
            "bonusKey": new GameText("Lexp")
        }),
        new CookingMealBase(9, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 9,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Pizza"),
            "cookingReq": 350,
            "bonusQty": 9,
            "bonusText": new GameText("+{%_New_Mob_Breed_Odds"),
            "description": new GameText("Mama_mia_mahhh_piiiiiiiizzza!!!_Wait_I_already_did_that_joke,_replace_this_one"),
            "bonusKey": new GameText("Npet")
        }),
        new CookingMealBase(10, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Apple"),
            "cookingReq": 500,
            "bonusQty": 5,
            "bonusText": new GameText("+{_Base_DEF"),
            "description": new GameText("Aw_jeez_Richard,_I_sure_am_hungry_for_apples!"),
            "bonusKey": new GameText("Def")
        }),
        new CookingMealBase(11, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Pancakes"),
            "cookingReq": 700,
            "bonusQty": 2,
            "bonusText": new GameText("+{Px_Line_Width_in_Lab"),
            "description": new GameText("Ohhh,_they're_called_'pan'cakes_because_they're_like_cakes_made_in_a_pan_haha"),
            "bonusKey": new GameText("PxLine")
        }),
        new CookingMealBase(12, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Corndog"),
            "cookingReq": 1000,
            "bonusQty": 12,
            "bonusText": new GameText("+{%_Meal_Cooking_Speed"),
            "description": new GameText("Ohhh,_they're_called_'corn'dogs_because..._wait,_why_are_they_called_corndogs?"),
            "bonusKey": new GameText("Mcook")
        }),
        new CookingMealBase(13, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cabbage"),
            "cookingReq": 1400,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Cooking_Spd_per_Ten"),
            "description": new GameText("Ten_means_every_10_total_kitchen_upgrade_LVs!_That's_one_IMPORTANT_vegetable!"),
            "bonusKey": new GameText("KitchenEff")
        }),
        new CookingMealBase(14, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Potato_P_Pastry"),
            "cookingReq": 2000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Lower_Egg_Creation_Time"),
            "description": new GameText("Yuhhhh_it's_that_Triple_P_threat!_Look_out_for_them_P's_bro!"),
            "bonusKey": new GameText("TimeEgg")
        }),
        new CookingMealBase(15, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Dango"),
            "cookingReq": 3000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Lower_Kitchen_Costs"),
            "description": new GameText("Look,_I'm_not_sure_what_these_are_either,_just_go_with_it."),
            "bonusKey": new GameText("KitchC")
        }),
        new CookingMealBase(16, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sourish_Fish"),
            "cookingReq": 4000,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_VIP_Library_PTS"),
            "description": new GameText("Shhh_stop_saying_they're_sweet,_you're_gonna_get_me_in_trouble!"),
            "bonusKey": new GameText("VIP")
        }),
        new CookingMealBase(17, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Octoplop"),
            "cookingReq": 5000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Total_Damage"),
            "description": new GameText("They_really_did_just_plop_an_octopus_on_a_plate_and_call_it_a_day."),
            "bonusKey": new GameText("TotDmg")
        }),
        new CookingMealBase(18, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Croissant"),
            "cookingReq": 8000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Mob_Fighting_Damage"),
            "description": new GameText("Carl_loves_these!"),
            "bonusKey": new GameText("PetDmg")
        }),
        new CookingMealBase(19, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Canopy"),
            "cookingReq": 12500,
            "bonusQty": 10,
            "bonusText": new GameText("+{%_Recipe_Cooking_Spd"),
            "description": new GameText("...oh,_you_said_'Can_of_Pea's._You_know,_that_does_make_a_lot_more_sense."),
            "bonusKey": new GameText("Rcook")
        }),
        new CookingMealBase(20, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cannoli"),
            "cookingReq": 20000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_PTS_in_Tower_Defence"),
            "description": new GameText("Ain't_got_no_joke_for_this_one,_it's_existence_is_enough_of_a_joke."),
            "bonusKey": new GameText("TDpts")
        }),
        new CookingMealBase(21, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cheese"),
            "cookingReq": 35000,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Cooking_EXP"),
            "description": new GameText("Sourced_organically,_straight_from_the_moon!"),
            "bonusKey": new GameText("CookExp")
        }),
        new CookingMealBase(22, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sawdust"),
            "cookingReq": 50000,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Lab_EXP"),
            "description": new GameText("'Id_rather_starve_than_eat_that'_-_Angie,_2021"),
            "bonusKey": new GameText("Lexp")
        }),
        new CookingMealBase(23, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Eggplant"),
            "cookingReq": 75000,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Mob_Breedability_Rate"),
            "description": new GameText("Idk_what_you_Zoomers_are_up_to_with_those_eggplant_emojis,_but_I_don't_like_it..."),
            "bonusKey": new GameText("Breed")
        }),
        new CookingMealBase(24, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cheesy_Bread"),
            "cookingReq": 110000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Total_Accuracy"),
            "description": new GameText("Another_bread_meal?_Wow_so_unoriginal,_I'm_glad_I_already_left_a_1_star_rating."),
            "bonusKey": new GameText("TotAcc")
        }),
        new CookingMealBase(25, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Wild_Boar"),
            "cookingReq": 200000,
            "bonusQty": 2,
            "bonusText": new GameText("+{Px_Line_Width_in_Lab"),
            "description": new GameText("It's_not_really_wild_anymore_is_it,_it_looks_kinda_dead_and_roasted."),
            "bonusKey": new GameText("PxLine")
        }),
        new CookingMealBase(26, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Donut"),
            "cookingReq": 300000,
            "bonusQty": 15,
            "bonusText": new GameText("+{%_New_Mob_Breed_Odds"),
            "description": new GameText("Mmmmm..._doooooooonut..."),
            "bonusKey": new GameText("Npet")
        }),
        new CookingMealBase(27, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Riceball"),
            "cookingReq": 500000,
            "bonusQty": 3,
            "bonusText": new GameText("+{%_Skill_Efficiency"),
            "description": new GameText("Dude_it's_just_a_ball_of_rice,_like_what_do_you_want_me_to_say_about_it?"),
            "bonusKey": new GameText("Seff")
        }),
        new CookingMealBase(28, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cauliflower"),
            "cookingReq": 750000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Basic_Atk_Speed"),
            "description": new GameText("The_white_part_is_called_Curd!_Hmm,_time_to_recategorize_this_as_an_educational_game!"),
            "bonusKey": new GameText("AtkSpd")
        }),
        new CookingMealBase(29, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Durian_Fruit"),
            "cookingReq": 1000000,
            "bonusQty": 6,
            "bonusText": new GameText("+{%_Lower_Kitchen_costs"),
            "description": new GameText("This_must_have_been_in_the_room_when_Kurt_said_it_smelled_like_'teen_spirit'..."),
            "bonusKey": new GameText("KitchC")
        }),
        new CookingMealBase(30, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Orange"),
            "cookingReq": 1500000,
            "bonusQty": 3,
            "bonusText": new GameText("+{%_VIP_Library_PTS"),
            "description": new GameText("The_true_arch-nemesis_of_rappers_and_poets_alike."),
            "bonusKey": new GameText("VIP")
        }),
        new CookingMealBase(31, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bunt_Cake"),
            "cookingReq": 3000000,
            "bonusQty": 7,
            "bonusText": new GameText("+{%_Cash_from_Monsters"),
            "description": new GameText("Bunt_cake_more_like_Punt_cake_because_I'm_kicking_this_trash_straight_to_the_garbage."),
            "bonusKey": new GameText("Cash")
        }),
        new CookingMealBase(32, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Chocala_Truffle"),
            "cookingReq": 5000000,
            "bonusQty": 25,
            "bonusText": new GameText("+{%_New_Mob_Breed_Odds"),
            "description": new GameText("I_mean_it's_got_a_bite_taken_out_of_it,_pretty_gross."),
            "bonusKey": new GameText("Npet")
        }),
        new CookingMealBase(33, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Leek"),
            "cookingReq": 8000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_skilling_prowess"),
            "description": new GameText("Prowess_lowers_the_efficiency_needed_when_efficiency_bar_is_orange_in_AFK_info"),
            "bonusKey": new GameText("Sprow")
        }),
        new CookingMealBase(34, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fortune_Cookie"),
            "cookingReq": 12000000,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_Library_Checkout_Spd"),
            "description": new GameText("It_reads:_'Salvation_lies_not_within_enjoying_video_games,_but_from_gitting_gud_at_them'"),
            "bonusKey": new GameText("Lib")
        }),
        new CookingMealBase(35, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Pretzel"),
            "cookingReq": 20000000,
            "bonusQty": 7,
            "bonusText": new GameText("+{%_Lab_EXP"),
            "description": new GameText("I_love_pretzels,_people_really_be_sleepin'_on_the_versatility_they_bring_to_the_table!"),
            "bonusKey": new GameText("Lexp")
        }),
        new CookingMealBase(36, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sea_Urchin"),
            "cookingReq": 30000000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Critters_from_traps"),
            "description": new GameText("At_least_one_person_reading_this_has_eating_one_of_these._Oh,_it's_you?_Good_for_you."),
            "bonusKey": new GameText("Critter")
        }),
        new CookingMealBase(37, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Mashed_Potato"),
            "cookingReq": 40000000,
            "bonusQty": 6,
            "bonusText": new GameText("+{%_Cooking_EXP"),
            "description": new GameText("This_nutritious_meal_reminds_me_of_the_potato_monster_from_that_IdleOn_video_game!"),
            "bonusKey": new GameText("CookExp")
        }),
        new CookingMealBase(38, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Mutton"),
            "cookingReq": 90000000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Crit_Chance"),
            "description": new GameText("Yeap_I_tell_you_hwat_Bobby,_this_is_a_real_man's_meal_right_here!"),
            "bonusKey": new GameText("Crit")
        }),
        new CookingMealBase(39, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Wedding_Cake"),
            "cookingReq": 135000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Mob_Fighting_Damage"),
            "description": new GameText("Imagine_getting_married_lol_so_cringe_haha_am_I_right??!?!_High-five,_fellow_kids!"),
            "bonusKey": new GameText("PetDmg")
        }),
        new CookingMealBase(40, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Eel"),
            "cookingReq": 200000000,
            "bonusQty": 1,
            "bonusText": new GameText("+{%_Line_Width_in_Lab"),
            "description": new GameText("The_younger_sibling_of_the_Loch_Ness_Monster._He's_real,_but_no_one_really_cares."),
            "bonusKey": new GameText("LinePct")
        }),
        new CookingMealBase(41, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Whipped_Cocoa"),
            "cookingReq": 300000000,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_Skill_Efficiency"),
            "description": new GameText("Why_is_this_being_served_on_a_plate?_Was_the_cup_not_good_enough_for_you??"),
            "bonusKey": new GameText("Seff")
        }),
        new CookingMealBase(42, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Onion"),
            "cookingReq": 500000000,
            "bonusQty": 3,
            "bonusText": new GameText("+{%_Total_Damage"),
            "description": new GameText("No,_I'm_not_crying,_this_onion_is_just_stimulating_the_lachrymal_glands_in_my_eyes."),
            "bonusKey": new GameText("TotDmg")
        }),
        new CookingMealBase(43, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Soda"),
            "cookingReq": 700000000,
            "bonusQty": 20,
            "bonusText": new GameText("+{%_Meal_Cooking_Speed"),
            "description": new GameText("Yea_those_red_marks_are_grill_marks,_our_chef_doesn't_know_what_he's_doing."),
            "bonusKey": new GameText("Mcook")
        }),
        new CookingMealBase(44, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sushi_Roll"),
            "cookingReq": 900000000,
            "bonusQty": 7,
            "bonusText": new GameText("+{%_VIP_Library_PTS"),
            "description": new GameText("For_something_called_a_'sushi_roll',_it_isn't_moving_around_very_much."),
            "bonusKey": new GameText("VIP")
        }),
        new CookingMealBase(45, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Buncha_Banana"),
            "cookingReq": 1250000000,
            "bonusQty": 4,
            "bonusText": new GameText("+{_Max_LVs_for_TPPST"),
            "description": new GameText("TPPST_stands_for_TP_Pete_Star_Talent,_the_one_that_boosts_stamps!"),
            "bonusKey": new GameText("TPpete")
        }),
        new CookingMealBase(46, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Pumpkin"),
            "cookingReq": 1700000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Liquid_Cap"),
            "description": new GameText("Specifically_for_Liquid_Types_1_and_2_in_the_Alchemy_skill!"),
            "bonusKey": new GameText("Liquid12")
        }),
        new CookingMealBase(47, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cotton_Candy"),
            "cookingReq": 4000000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Divinity_EXP"),
            "description": new GameText("The_most_exquisite_of_fairground_cuisine!"),
            "bonusKey": new GameText("DivExp")
        }),
        new CookingMealBase(48, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Massive_Fig"),
            "cookingReq": 7000000000,
            "bonusQty": 3,
            "bonusText": new GameText("+{%_Total_Damage"),
            "description": new GameText("This_thing_has_gotta_weigh_at_least_30!"),
            "bonusKey": new GameText("TotDmg")
        }),
        new CookingMealBase(49, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Chef_Geustloaf"),
            "cookingReq": 10000000000,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_Bits_Gain_in_Gaming"),
            "description": new GameText("How_DARE_you_question_the_honorable_Chef_Geustloaf's_cooking_abilities!"),
            "bonusKey": new GameText("GamingBits")
        }),
        new CookingMealBase(50, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Kiwi_Fruit"),
            "cookingReq": 14000000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Liquid_Cap"),
            "description": new GameText("Specifically_for_Liquid_Types_3_and_4_in_the_Alchemy_skill!"),
            "bonusKey": new GameText("Liquid34")
        }),
        new CookingMealBase(51, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Popped_Corn"),
            "cookingReq": 20000000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Sailing_Speed"),
            "description": new GameText("Effectively_no_different_than_a_normal_bowl_of_popcorn,_but_it's_still_impressive!"),
            "bonusKey": new GameText("Sailing")
        }),
        new CookingMealBase(52, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Double_Cherry"),
            "cookingReq": 32000000000,
            "bonusQty": 30,
            "bonusText": new GameText("+{%_Meal_Cooking_Spd"),
            "description": new GameText("So_like..._why_did_the_yellow_circle_want_these_again?_This_bonus_is_pretty_bad."),
            "bonusKey": new GameText("Mcook")
        }),
        new CookingMealBase(53, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Ratatouey"),
            "cookingReq": 52000000000,
            "bonusQty": 8,
            "bonusText": new GameText("+{%_Lower_Kitchen_costs"),
            "description": new GameText("Hey_cmon_man_how_should_I_know_how_to_spell_Ratatouille,_there's_no_France_remember?"),
            "bonusKey": new GameText("KitchC")
        }),
        new CookingMealBase(54, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Giant_Tomato"),
            "cookingReq": 90000000000,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Gaming_EXP"),
            "description": new GameText("It's_big,_it's_large,_it's_round,_it's_red,_and_it'll_fill_you_up_thats_for_sure!"),
            "bonusKey": new GameText("GamingExp")
        }),
        new CookingMealBase(55, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Wrath_Grapes"),
            "cookingReq": 130000000000,
            "bonusQty": 4,
            "bonusText": new GameText("+{%_Divinity_EXP"),
            "description": new GameText("I'd_be_angry_too_if_I_were_a_grape."),
            "bonusKey": new GameText("DivExp")
        }),
        new CookingMealBase(56, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sausy_Sausage"),
            "cookingReq": 225000000000,
            "bonusQty": 6,
            "bonusText": new GameText("+{%_Bits_Gain_in_Gaming"),
            "description": new GameText("Plump_innit!_Would_go_great_with_some_momey_milk!"),
            "bonusKey": new GameText("GamingBits")
        }),
        new CookingMealBase(57, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Seasoned_Marrow"),
            "cookingReq": 350000000000,
            "bonusQty": 3,
            "bonusText": new GameText("+{%_Farming_EXP"),
            "description": new GameText("You_ate_all_the_edible_stuff_around_the_bone?_Why_not_try_the_stuff_inside_the_bone!"),
            "bonusKey": new GameText("zFarmExp")
        }),
        new CookingMealBase(58, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sticky_Bun"),
            "cookingReq": 700000000000,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Essence_Gain"),
            "description": new GameText("You_know,_Summoning_Essence,_the_currency_for_the_Summoning_Skill_in_World_6_bro!"),
            "bonusKey": new GameText("zSumEss")
        }),
        new CookingMealBase(59, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Frazzleberry"),
            "cookingReq": 1000000000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Sneaking_EXP"),
            "description": new GameText("Big._Blue._Beautiful._Boing._Boat._Broom._Balls._Backgammon._Bort."),
            "bonusKey": new GameText("zSneakExp")
        }),
        new CookingMealBase(60, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("MrLoin_Steak"),
            "cookingReq": 1700000000000,
            "bonusQty": 6,
            "bonusText": new GameText("+{%_Jade_Gain"),
            "description": new GameText("Jade_is_the_currency_for_the_Sneaking_Skill_in_World_6_my_man!"),
            "bonusKey": new GameText("zJade")
        }),
        new CookingMealBase(61, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Large_Pohayoh"),
            "cookingReq": 6000000000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Summoning_EXP"),
            "description": new GameText("Aye_lad_if_thah_ain't_tha_larjes'_fookin'_poh'ay'oh_eyev_evah_seen_wih_me_own_eyes!"),
            "bonusKey": new GameText("zSummonExp")
        }),
        new CookingMealBase(62, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bill_Jack_Pep"),
            "cookingReq": 35000000000000,
            "bonusQty": 5,
            "bonusText": new GameText("+{%_Crop_Evo_Chance"),
            "description": new GameText("For_farming!_Crop_Evo_chance_is_for_the_Farming_skill_in_World_6,_not_gaming!"),
            "bonusKey": new GameText("zCropEvo")
        }),
        new CookingMealBase(63, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 40,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Burned_Mello"),
            "cookingReq": 90000000000000,
            "bonusQty": 40,
            "bonusText": new GameText("+{%_Meal_Cooking_Spd"),
            "description": new GameText("IMPORTANT,_this_bonus_DOUBLES_at_Farming_Lv_50._Triples_at_Farming_Lv_100,_and_so_on!"),
            "bonusKey": new GameText("zMealFarm")
        }),
        new CookingMealBase(64, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Yumi_Peachring"),
            "cookingReq": 800000000000000,
            "bonusQty": 2,
            "bonusText": new GameText("+{%_Gold_Food_bonus"),
            "description": new GameText("This_boosts_ALL_Golden_food,_insane!"),
            "bonusKey": new GameText("zGoldFood")
        }),
        new CookingMealBase(65, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Plumpcakes"),
            "cookingReq": 6000000000000000,
            "bonusQty": 6,
            "bonusText": new GameText("+{%_Total_Damage"),
            "description": new GameText("Ohhh,_they're_called_'plump'cakes_because_they're_dummy_thicc_can_I_get_an_amen!"),
            "bonusKey": new GameText("TotDmg")
        }),
        new CookingMealBase(66, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 9,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Nyanborgir"),
            "cookingReq": 5e+16,
            "bonusQty": 9,
            "bonusText": new GameText("+{%_Crop_Evo_Chance"),
            "description": new GameText("It's_the_greatest_meal_ever!_Bonus_DOUBLES_at_Summoning_Lv_50,_Triples_at_100,_etc"),
            "bonusKey": new GameText("zCropEvoSumm")
        }),
        new CookingMealBase(67, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.07,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Tempura_Shrimp"),
            "cookingReq": 2.5e+43,
            "bonusQty": 0.07,
            "bonusText": new GameText("+{%_Spelunking_EXP"),
            "description": new GameText("Ah_yes,_the_Chicken_Wings_of_the_sea..._Shrimply_delicious."),
            "bonusKey": new GameText("SplkExp")
        }),
        new CookingMealBase(68, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.03,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Woahtermelon"),
            "cookingReq": 5e+48,
            "bonusQty": 0.03,
            "bonusText": new GameText("+{%_lower_Spelunk_costs"),
            "description": new GameText("IMPORTANT,_this_bonus_DOUBLES_once_your_first_character_reaches_Lv_50_Spelunking!"),
            "bonusKey": new GameText("SplkUpg")
        }),
        new CookingMealBase(69, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cookies"),
            "cookingReq": 8.8888e+53,
            "bonusQty": 0.3,
            "bonusText": new GameText("+{%_Spelunking_POW"),
            "description": new GameText("They're_pipin'_hot,_fresh_outta_the_oven..._wait,_what_oven?"),
            "bonusKey": new GameText("SplkPOW")
        }),
        new CookingMealBase(70, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Singing_Seed"),
            "cookingReq": 1e+59,
            "bonusQty": 0.2,
            "bonusText": new GameText("+{%_Amber_from_Spelunking"),
            "description": new GameText("You're_asking_me_will_my_love_grow?_Pistachioooooh_ohhh,_Pishaaaaaaachio!!!"),
            "bonusKey": new GameText("SplkAmb")
        }),
        new CookingMealBase(71, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Tasty_Treat"),
            "cookingReq": 1e+61,
            "bonusQty": 0.01,
            "bonusText": new GameText("+{%_Polymer_Refinery_Spd"),
            "description": new GameText("Hey_look!_It's..._wait,_where's_this_from?_I_know_I_recognize_it_from_somewhere..."),
            "bonusKey": new GameText("PolyRefSpd")
        }),
        new CookingMealBase(72, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Giga_Chip"),
            "cookingReq": 1e+64,
            "bonusQty": 0.01,
            "bonusText": new GameText("+{%_Research_EXP"),
            "description": new GameText("People_always_say_'That's_Not_Yo_chip'_for_some_reason..._This_is_YES_yo_chip!"),
            "bonusKey": new GameText("ResearchXP")
        }),
        new CookingMealBase(73, <CookingMealModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.02,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Divorce_Cake"),
            "cookingReq": 1e+66,
            "bonusQty": 0.02,
            "bonusText": new GameText("+{%_Mine_Currency_gain"),
            "description": new GameText("Mine_Currency_is_used_in_Mr._Minehead's_Depth_Charge_shop_in_World_7!"),
            "bonusKey": new GameText("MineCurr")
        })    
]
}
