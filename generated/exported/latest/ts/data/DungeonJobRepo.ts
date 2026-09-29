import { DungeonJobModel } from '../model/dungeonJobModel';
import { GameText } from '../model/gameText';

export class DungeonJobBase { constructor(public index: number, public data: DungeonJobModel) { } }



export const initDungeonJobRepo = () => {
    return [    
        new DungeonJobBase(0, <DungeonJobModel>{
            "index": 0,
            "description": new GameText("Collect_goldfish_from_the_water_reservoire._{s_left."),
            "requiredAmount": 2,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(1, <DungeonJobModel>{
            "index": 1,
            "description": new GameText("Take_damage_from_any_monster._{s_left."),
            "requiredAmount": 3,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(2, <DungeonJobModel>{
            "index": 2,
            "description": new GameText("Defeat_Flake_monsters._{s_left."),
            "requiredAmount": 9,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(3, <DungeonJobModel>{
            "index": 3,
            "description": new GameText("Collect_plat_ore_from_the_flake_rock._{s_left."),
            "requiredAmount": 3,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(4, <DungeonJobModel>{
            "index": 4,
            "description": new GameText("Defeat_monsters_of_any_kind._{s_left."),
            "requiredAmount": 12,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(5, <DungeonJobModel>{
            "index": 5,
            "description": new GameText("Defeat_monsters_within_50_pixels_of_a_party_member._{s_left."),
            "requiredAmount": 5,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(6, <DungeonJobModel>{
            "index": 6,
            "description": new GameText("Run_around_and_cover_some_distance._{s_left."),
            "requiredAmount": 20,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(7, <DungeonJobModel>{
            "index": 7,
            "description": new GameText("Pick_up_a_penguin_critter._{s_left."),
            "requiredAmount": 1,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(8, <DungeonJobModel>{
            "index": 8,
            "description": new GameText("Defeat_an_Ice_Guard._{s_left."),
            "requiredAmount": 1,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(9, <DungeonJobModel>{
            "index": 9,
            "description": new GameText("Defeat_Mamooth_monsters._{s_left."),
            "requiredAmount": 8,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(10, <DungeonJobModel>{
            "index": 10,
            "description": new GameText("Collect_logs_from_the_wispy_tree._{s_left."),
            "requiredAmount": 3,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(11, <DungeonJobModel>{
            "index": 11,
            "description": new GameText("Block_damage_from_any_monster._{s_left."),
            "requiredAmount": 1,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(12, <DungeonJobModel>{
            "index": 12,
            "description": new GameText("Defeat_Snowman_monsters._{s_left."),
            "requiredAmount": 8,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(13, <DungeonJobModel>{
            "index": 13,
            "description": new GameText("Collect_jellyfish_from_the_water_reservoire._{s_left."),
            "requiredAmount": 1,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(14, <DungeonJobModel>{
            "index": 14,
            "description": new GameText("Pick_up_ice_cubes_dropped_by_mobs._{s_left."),
            "requiredAmount": 10,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(15, <DungeonJobModel>{
            "index": 15,
            "description": new GameText("Defeat_Thermister_monsters._{s_left."),
            "requiredAmount": 7,
            "unreadColumn2": 0,
            "clearsProgress": false
        }),
        new DungeonJobBase(16, <DungeonJobModel>{
            "index": 16,
            "description": new GameText("Pick_up_a_bunny_critter._{s_left."),
            "requiredAmount": 1,
            "unreadColumn2": 0,
            "clearsProgress": true
        }),
        new DungeonJobBase(17, <DungeonJobModel>{
            "index": 17,
            "description": new GameText("Defeat_Neyeptune_monsters._{s_left."),
            "requiredAmount": 7,
            "unreadColumn2": 0,
            "clearsProgress": false
        })    
]
}
