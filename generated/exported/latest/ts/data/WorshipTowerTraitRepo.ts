import { GameText } from '../model/gameText';
import { WorshipTowerTraitModel } from '../model/worshipTowerTraitModel';

export class WorshipTowerTraitBase { constructor(public index: number, public data: WorshipTowerTraitModel) { } }



export const initWorshipTowerTraitRepo = () => {
    return [    
        new WorshipTowerTraitBase(0, <WorshipTowerTraitModel>{
            "bonus": new GameText("+{%_chance_to_multi_hit"),
            "bonusValue": 25,
            "bonusStat": 3,
            "upgradedBonus": new GameText("Hits_push_back_Non_Gigao_enemies_by_+{_pixels"),
            "upgradedBonusValue": 5,
            "upgradedBonusStat": 5
        }),
        new WorshipTowerTraitBase(1, <WorshipTowerTraitModel>{
            "bonus": new GameText("+{%_chance_to_throw_2_fireballs"),
            "bonusValue": 15,
            "bonusStat": 4,
            "upgradedBonus": new GameText("+{%_bigger_Explosion_radius"),
            "upgradedBonusValue": 25,
            "upgradedBonusStat": 5
        }),
        new WorshipTowerTraitBase(2, <WorshipTowerTraitModel>{
            "bonus": new GameText("Boulders_travel_+{%_farther"),
            "bonusValue": 50,
            "bonusStat": 4,
            "upgradedBonus": new GameText("Boulders_can_hit_+{_more_enemies"),
            "upgradedBonusValue": 2,
            "upgradedBonusStat": 5
        }),
        new WorshipTowerTraitBase(3, <WorshipTowerTraitModel>{
            "bonus": new GameText("Freezing_effect_slows_enemies_+{%_more"),
            "bonusValue": 15,
            "bonusStat": 4,
            "upgradedBonus": new GameText("Monsters_stay_frozen_+{_seconds_longer"),
            "upgradedBonusValue": 2,
            "upgradedBonusStat": 5
        }),
        new WorshipTowerTraitBase(4, <WorshipTowerTraitModel>{
            "bonus": new GameText("+{%_dmg_to_monsters_below_60%_HP"),
            "bonusValue": 200,
            "bonusStat": 4,
            "upgradedBonus": new GameText("All_towers_in_range_gain_+{%_crit_chance"),
            "upgradedBonusValue": 20,
            "upgradedBonusStat": 1
        }),
        new WorshipTowerTraitBase(5, <WorshipTowerTraitModel>{
            "bonus": new GameText("Other_towers_in_range_get_+{%_speed"),
            "bonusValue": 25,
            "bonusStat": 0,
            "upgradedBonus": new GameText("All_towers_in_entire_map_get_+{%_dmg"),
            "upgradedBonusValue": 15,
            "upgradedBonusStat": 9
        }),
        new WorshipTowerTraitBase(6, <WorshipTowerTraitModel>{
            "bonus": new GameText("+{_max_Underlings_from_this_tower"),
            "bonusValue": 1,
            "bonusStat": 4,
            "upgradedBonus": new GameText("Underlings_push_mobs_back_+{%_farther"),
            "upgradedBonusValue": 25,
            "upgradedBonusStat": 5
        }),
        new WorshipTowerTraitBase(7, <WorshipTowerTraitModel>{
            "bonus": new GameText("Poison_clouds_last_+{_seconds_longer"),
            "bonusValue": 5,
            "bonusStat": 4,
            "upgradedBonus": new GameText("Clouds_hit_monsters_+{%_more_often"),
            "upgradedBonusValue": 30,
            "upgradedBonusStat": 5
        }),
        new WorshipTowerTraitBase(8, <WorshipTowerTraitModel>{
            "bonus": new GameText("+{%_chance_on_cast_for_fast_cooldown"),
            "bonusValue": 25,
            "bonusStat": 4,
            "upgradedBonus": new GameText("All_towers_in_entire_map_get_+{%_dmg"),
            "upgradedBonusValue": 20,
            "upgradedBonusStat": 9
        })    
]
}
