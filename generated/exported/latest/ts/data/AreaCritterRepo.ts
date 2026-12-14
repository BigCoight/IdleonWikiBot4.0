import { AreaFeatureModel } from '../model/areaFeatureModel';
import { GameText } from '../model/gameText';

export class AreaFeatureBase { constructor(public index: number, public data: AreaFeatureModel) { } }



export const initAreaCritterRepo = () => {
    return [    
        new AreaFeatureBase(0, <AreaFeatureModel>{
            "map": 16,
            "area": new GameText("Jungle Perimeter"),
            "world": "Blunder Hills",
            "kind": "critter",
            "name": new GameText("Froge"),
            "id": "Critter1",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(1, <AreaFeatureModel>{
            "map": 54,
            "area": new GameText("Salty Shores"),
            "world": "Yum-Yum Desert",
            "kind": "critter",
            "name": new GameText("Crabbo"),
            "id": "Critter2",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(2, <AreaFeatureModel>{
            "map": 62,
            "area": new GameText("The Ring"),
            "world": "Yum-Yum Desert",
            "kind": "critter",
            "name": new GameText("Scorpie"),
            "id": "Critter3",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(3, <AreaFeatureModel>{
            "map": 15,
            "area": new GameText("Rats Nest"),
            "world": "Blunder Hills",
            "kind": "critter",
            "name": new GameText("Mousey"),
            "id": "Critter4",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(4, <AreaFeatureModel>{
            "map": 18,
            "area": new GameText("Hollowed Trunk"),
            "world": "Blunder Hills",
            "kind": "critter",
            "name": new GameText("Owlio"),
            "id": "Critter5",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(5, <AreaFeatureModel>{
            "map": 104,
            "area": new GameText("The Stache Split"),
            "world": "Frostbite Tundra",
            "kind": "critter",
            "name": new GameText("Pingy"),
            "id": "Critter6",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(6, <AreaFeatureModel>{
            "map": 109,
            "area": new GameText("Thermonuclear Climb"),
            "world": "Frostbite Tundra",
            "kind": "critter",
            "name": new GameText("Bunny"),
            "id": "Critter7",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(7, <AreaFeatureModel>{
            "map": 66,
            "area": new GameText("Efaunt's Tomb"),
            "world": "Yum-Yum Desert",
            "kind": "critter",
            "name": new GameText("Dung Beat"),
            "id": "Critter8",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(8, <AreaFeatureModel>{
            "map": 116,
            "area": new GameText("Wam Wonderland"),
            "world": "Frostbite Tundra",
            "kind": "critter",
            "name": new GameText("Honker"),
            "id": "Critter9",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(9, <AreaFeatureModel>{
            "map": 158,
            "area": new GameText("Cocoa Tunnel"),
            "world": "Hyperion Nebula",
            "kind": "critter",
            "name": new GameText("Blobfish"),
            "id": "Critter10",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(10, <AreaFeatureModel>{
            "map": 256,
            "area": new GameText("Bamboo Laboredge"),
            "world": "Spirited Valley",
            "kind": "critter",
            "name": new GameText("Tuttle"),
            "id": "Critter11",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        })    
]
}
