import { GameText } from '../model/gameText';
import { TowerTraitModel } from '../model/towerTraitModel';

export class TowerTraitBase { constructor(public index: number, public data: TowerTraitModel) { } }



export const initTowerTraitRepo = () => {
    return [    
        new TowerTraitBase(0, <TowerTraitModel>{
            "bonus": new GameText("+{%_chance_to_multi_hit"),
            "x1": 25,
            "x2": 3,
            "upgradedBonus": new GameText("Hits_push_back_Non_Gigao_enemies_by_+{_pixels"),
            "x3": 5,
            "x4": 5
        }),
        new TowerTraitBase(1, <TowerTraitModel>{
            "bonus": new GameText("+{%_chance_to_throw_2_fireballs"),
            "x1": 15,
            "x2": 4,
            "upgradedBonus": new GameText("+{%_bigger_Explosion_radius"),
            "x3": 25,
            "x4": 5
        }),
        new TowerTraitBase(2, <TowerTraitModel>{
            "bonus": new GameText("Boulders_travel_+{%_farther"),
            "x1": 50,
            "x2": 4,
            "upgradedBonus": new GameText("Boulders_can_hit_+{_more_enemies"),
            "x3": 2,
            "x4": 5
        }),
        new TowerTraitBase(3, <TowerTraitModel>{
            "bonus": new GameText("Freezing_effect_slows_enemies_+{%_more"),
            "x1": 15,
            "x2": 4,
            "upgradedBonus": new GameText("Monsters_stay_frozen_+{_seconds_longer"),
            "x3": 2,
            "x4": 5
        }),
        new TowerTraitBase(4, <TowerTraitModel>{
            "bonus": new GameText("+{%_dmg_to_monsters_below_60%_HP"),
            "x1": 200,
            "x2": 4,
            "upgradedBonus": new GameText("All_towers_in_range_gain_+{%_crit_chance"),
            "x3": 20,
            "x4": 1
        }),
        new TowerTraitBase(5, <TowerTraitModel>{
            "bonus": new GameText("Other_towers_in_range_get_+{%_speed"),
            "x1": 25,
            "x2": 0,
            "upgradedBonus": new GameText("All_towers_in_entire_map_get_+{%_dmg"),
            "x3": 15,
            "x4": 9
        }),
        new TowerTraitBase(6, <TowerTraitModel>{
            "bonus": new GameText("+{_max_Underlings_from_this_tower"),
            "x1": 1,
            "x2": 4,
            "upgradedBonus": new GameText("Underlings_push_mobs_back_+{%_farther"),
            "x3": 25,
            "x4": 5
        }),
        new TowerTraitBase(7, <TowerTraitModel>{
            "bonus": new GameText("Poison_clouds_last_+{_seconds_longer"),
            "x1": 5,
            "x2": 4,
            "upgradedBonus": new GameText("Clouds_hit_monsters_+{%_more_often"),
            "x3": 30,
            "x4": 5
        }),
        new TowerTraitBase(8, <TowerTraitModel>{
            "bonus": new GameText("+{%_chance_on_cast_for_fast_cooldown"),
            "x1": 25,
            "x2": 4,
            "upgradedBonus": new GameText("All_towers_in_entire_map_get_+{%_dmg"),
            "x3": 20,
            "x4": 9
        })    
]
}
