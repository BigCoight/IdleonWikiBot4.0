import { GameText } from '../model/gameText';
import { MineheadOpponentRowModel } from '../model/mineheadOpponentRowModel';

export class MineheadOpponentRowBase { constructor(public index: number, public data: MineheadOpponentRowModel) { } }



export const initMineheadOpponent = () => {
    return [    
        new MineheadOpponentRowBase(0, <MineheadOpponentRowModel>{
            "position": 0,
            "opponentId": 20,
            "name": new GameText("Bronzehead"),
            "ordinal": new GameText("first"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("}x_Total_Damage_and_}x_Drop_Rate!_@_(NOTE:All_Bonuses_earned_from_beating_Opponents_affect_the_rest_of_the_game)"),
            "bonusAmount": 10,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(1, <MineheadOpponentRowModel>{
            "position": 1,
            "opponentId": 3,
            "name": new GameText("Gemhead"),
            "ordinal": new GameText("second"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{%_AFK_gains_for_Research!_This_affects_offline_Research,_you_get_100%_gains_if_you're_online!_Current_Research_AFK_rate:_$%."),
            "bonusAmount": 2,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(2, <MineheadOpponentRowModel>{
            "position": 2,
            "opponentId": 19,
            "name": new GameText("Yarnhead"),
            "ordinal": new GameText("third"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_new_Research_Magnifier_to_study_your_Observations!"),
            "bonusAmount": 1,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(3, <MineheadOpponentRowModel>{
            "position": 3,
            "opponentId": 16,
            "name": new GameText("Sashimihead"),
            "ordinal": new GameText("fourth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Increases_the_Max_LV_of_'Blooming_Axe'_upgrade_in_Breeding_by_+{_LVs"),
            "bonusAmount": 40,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(4, <MineheadOpponentRowModel>{
            "position": 4,
            "opponentId": 21,
            "name": new GameText("Bleckhead"),
            "ordinal": new GameText("fifth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{%_Damage_per_Weapon_POW._Based_on_your_current_weapon,_you're_getting_$x_Damage"),
            "bonusAmount": 1,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(5, <MineheadOpponentRowModel>{
            "position": 5,
            "opponentId": 17,
            "name": new GameText("Saturnhead"),
            "ordinal": new GameText("sixth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("All_of_Bubba_the_Seal's_upgrades_are_}x_cheaper_than_normal"),
            "bonusAmount": 100,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(6, <MineheadOpponentRowModel>{
            "position": 6,
            "opponentId": 1,
            "name": new GameText("Basshead"),
            "ordinal": new GameText("seventh"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Multiplies_Minehead_Currency_gain_by_}x"),
            "bonusAmount": 50,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(7, <MineheadOpponentRowModel>{
            "position": 7,
            "opponentId": 12,
            "name": new GameText("Kelphead"),
            "ordinal": new GameText("eighth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Unlock_another_Atom_for_your_Atom_Collider,_which_boosts_minehead_currency_gain_when_upgraded"),
            "bonusAmount": 1,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(8, <MineheadOpponentRowModel>{
            "position": 8,
            "opponentId": 14,
            "name": new GameText("Snouthead"),
            "ordinal": new GameText("ninth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_more_weekly_Exotic_Market_purchases_for_Farming,_and_first_few_purchases_cost_no_crops"),
            "bonusAmount": 2,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(9, <MineheadOpponentRowModel>{
            "position": 9,
            "opponentId": 26,
            "name": new GameText("Threadhead"),
            "ordinal": new GameText("tenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_Max_LVs_for_blessing_upgrades,_for_all_Divinities"),
            "bonusAmount": 80,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(10, <MineheadOpponentRowModel>{
            "position": 10,
            "opponentId": 8,
            "name": new GameText("Clownhead"),
            "ordinal": new GameText("eleventh"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{%_extra_AFK_gains_for_research"),
            "bonusAmount": 3,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(11, <MineheadOpponentRowModel>{
            "position": 11,
            "opponentId": 2,
            "name": new GameText("Goldhead"),
            "ordinal": new GameText("twelfth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("}x_multiplier_to_Bucks_gained_in_the_Sushi_Station"),
            "bonusAmount": 25,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(12, <MineheadOpponentRowModel>{
            "position": 12,
            "opponentId": 13,
            "name": new GameText("Maizehead"),
            "ordinal": new GameText("thirteenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_new_Magnifier,_with_which_you_can_more_carefully_observe_your_Observations!"),
            "bonusAmount": 1,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(13, <MineheadOpponentRowModel>{
            "position": 13,
            "opponentId": 9,
            "name": new GameText("Ironhead"),
            "ordinal": new GameText("fourteenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_LVs_for_your_Grind_Time_bubble_every_day"),
            "bonusAmount": 30,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(14, <MineheadOpponentRowModel>{
            "position": 14,
            "opponentId": 28,
            "name": new GameText("Purrhead"),
            "ordinal": new GameText("fifteenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{%_grand_discovery_chance_per_Spelunking_LV"),
            "bonusAmount": 2,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(15, <MineheadOpponentRowModel>{
            "position": 15,
            "opponentId": 5,
            "name": new GameText("Screamhead"),
            "ordinal": new GameText("sixteenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_daily_bubble_LVs_from_Kattlekruk_divinity"),
            "bonusAmount": 10,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(16, <MineheadOpponentRowModel>{
            "position": 16,
            "opponentId": 15,
            "name": new GameText("Ballhead"),
            "ordinal": new GameText("seventeenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("The_trapping_bonus_from_your_Magnesium_Atom_keeps_increasing_for_+{_extra_days"),
            "bonusAmount": 20,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(17, <MineheadOpponentRowModel>{
            "position": 17,
            "opponentId": 10,
            "name": new GameText("Grosshead"),
            "ordinal": new GameText("eighteenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("}x_higher_chance_to_grow_Chemical_Plants_in_Gaming"),
            "bonusAmount": 5,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(18, <MineheadOpponentRowModel>{
            "position": 18,
            "opponentId": 7,
            "name": new GameText("Blindhead"),
            "ordinal": new GameText("nineteenth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_more_Trimmed_Construction_Slot,_which_build_things_$x_faster"),
            "bonusAmount": 1,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(19, <MineheadOpponentRowModel>{
            "position": 19,
            "opponentId": 24,
            "name": new GameText("Detahead"),
            "ordinal": new GameText("twentieth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("}x_extra_Monument_AFK_Hours_gained_from_all_sources_for_all_monuments"),
            "bonusAmount": 25,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(20, <MineheadOpponentRowModel>{
            "position": 20,
            "opponentId": 0,
            "name": new GameText("Brainhead"),
            "ordinal": new GameText("twenty_first"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{_new_Magnifier,_further_expanding_your_capacity_to_scrutinize_and_systematically_examine_your_Observations"),
            "bonusAmount": 1,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(21, <MineheadOpponentRowModel>{
            "position": 21,
            "opponentId": 6,
            "name": new GameText("Raspberryhead"),
            "ordinal": new GameText("twenty_second"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("+{%_Hat_Rack_bonus_multi"),
            "bonusAmount": 2,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(22, <MineheadOpponentRowModel>{
            "position": 22,
            "opponentId": 18,
            "name": new GameText("Leopahead"),
            "ordinal": new GameText("twenty_third"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("}x_daily_amber_gains_from_your_Biggest_Hauls_in_Spelunking"),
            "bonusAmount": 50,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(23, <MineheadOpponentRowModel>{
            "position": 23,
            "opponentId": 4,
            "name": new GameText("Baldhead"),
            "ordinal": new GameText("twenty_fourth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 23,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(24, <MineheadOpponentRowModel>{
            "position": 24,
            "opponentId": 22,
            "name": new GameText("Royalhead"),
            "ordinal": new GameText("twenty_fifth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 24,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(25, <MineheadOpponentRowModel>{
            "position": 25,
            "opponentId": 11,
            "name": new GameText("Stouthead"),
            "ordinal": new GameText("twenty_sixth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 25,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(26, <MineheadOpponentRowModel>{
            "position": 26,
            "opponentId": 23,
            "name": new GameText("Chillhead"),
            "ordinal": new GameText("twenty_seventh"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 26,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(27, <MineheadOpponentRowModel>{
            "position": 27,
            "opponentId": 25,
            "name": new GameText("Summerhead"),
            "ordinal": new GameText("twenty_eighth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 27,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(28, <MineheadOpponentRowModel>{
            "position": 28,
            "opponentId": 27,
            "name": new GameText("Tentahead"),
            "ordinal": new GameText("twenty_ninth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 28,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(29, <MineheadOpponentRowModel>{
            "position": 29,
            "opponentId": 29,
            "name": new GameText("Humungohead"),
            "ordinal": new GameText("thirtieth"),
            "title": new GameText("the_honorable"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 29,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(30, <MineheadOpponentRowModel>{
            "position": 30,
            "opponentId": 30,
            "name": new GameText("Mr_Minehead"),
            "ordinal": new GameText("final"),
            "title": new GameText("the_big_man_himself"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 30,
            "hitPoints": undefined,
            "depthCharges": undefined
        }),
        new MineheadOpponentRowBase(31, <MineheadOpponentRowModel>{
            "position": 31,
            "opponentId": 31,
            "name": new GameText("Boghead"),
            "ordinal": new GameText("permanent"),
            "title": new GameText("the_never_ending"),
            "bonus": new GameText("Nothing..._yet..."),
            "bonusAmount": 31,
            "hitPoints": undefined,
            "depthCharges": undefined
        })    
]
}
