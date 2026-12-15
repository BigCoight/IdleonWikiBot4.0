import { AreaFeatureModel } from '../model/areaFeatureModel';
import { GameText } from '../model/gameText';

export class AreaFeatureBase { constructor(public index: number, public data: AreaFeatureModel) { } }



export const initAreaPortalRepo = () => {
    return [    
        new AreaFeatureBase(0, <AreaFeatureModel>{
            "map": 0,
            "area": new GameText("Blunder Hills"),
            "world": "Blunder Hills",
            "kind": "portal",
            "name": new GameText("Yum-Yum Desert"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": false
        }),
        new AreaFeatureBase(1, <AreaFeatureModel>{
            "map": 7,
            "area": new GameText("Freefall Caverns"),
            "world": "Blunder Hills",
            "kind": "portal",
            "name": new GameText("The Royal Castle"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 2,
            "sideRoom": true
        }),
        new AreaFeatureBase(2, <AreaFeatureModel>{
            "map": 24,
            "area": new GameText("Vegetable Patch"),
            "world": "Blunder Hills",
            "kind": "portal",
            "name": new GameText("Spike Surprise"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 2,
            "sideRoom": true
        }),
        new AreaFeatureBase(3, <AreaFeatureModel>{
            "map": 27,
            "area": new GameText("Encroaching Forest Villas"),
            "world": "Blunder Hills",
            "kind": "portal",
            "name": new GameText("Spike Surprise"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": true
        }),
        new AreaFeatureBase(4, <AreaFeatureModel>{
            "map": 50,
            "area": new GameText("YumYum Grotto"),
            "world": "Yum-Yum Desert",
            "kind": "portal",
            "name": new GameText("Frostbite Tundra"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": false
        }),
        new AreaFeatureBase(5, <AreaFeatureModel>{
            "map": 50,
            "area": new GameText("YumYum Grotto"),
            "world": "Yum-Yum Desert",
            "kind": "portal",
            "name": new GameText("Blunder Hills"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 3,
            "sideRoom": false
        }),
        new AreaFeatureBase(6, <AreaFeatureModel>{
            "map": 100,
            "area": new GameText("Frostbite Towndra"),
            "world": "Frostbite Tundra",
            "kind": "portal",
            "name": new GameText("Hyperion Nebula"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": false
        }),
        new AreaFeatureBase(7, <AreaFeatureModel>{
            "map": 100,
            "area": new GameText("Frostbite Towndra"),
            "world": "Frostbite Tundra",
            "kind": "portal",
            "name": new GameText("Yum-Yum Desert"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 3,
            "sideRoom": false
        }),
        new AreaFeatureBase(8, <AreaFeatureModel>{
            "map": 150,
            "area": new GameText("Outer World Town"),
            "world": "Hyperion Nebula",
            "kind": "portal",
            "name": new GameText("Frostbite Tundra"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 0,
            "sideRoom": false
        }),
        new AreaFeatureBase(9, <AreaFeatureModel>{
            "map": 150,
            "area": new GameText("Outer World Town"),
            "world": "Hyperion Nebula",
            "kind": "portal",
            "name": new GameText("Smolderin' Plateau"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": false
        }),
        new AreaFeatureBase(10, <AreaFeatureModel>{
            "map": 200,
            "area": new GameText("Magma Rivertown"),
            "world": "Smolderin' Plateau",
            "kind": "portal",
            "name": new GameText("Hyperion Nebula"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 0,
            "sideRoom": false
        }),
        new AreaFeatureBase(11, <AreaFeatureModel>{
            "map": 200,
            "area": new GameText("Magma Rivertown"),
            "world": "Smolderin' Plateau",
            "kind": "portal",
            "name": new GameText("Spirited Valley"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": false
        }),
        new AreaFeatureBase(12, <AreaFeatureModel>{
            "map": 250,
            "area": new GameText("Spirit Village"),
            "world": "Spirited Valley",
            "kind": "portal",
            "name": new GameText("Smolderin' Plateau"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 0,
            "sideRoom": false
        }),
        new AreaFeatureBase(13, <AreaFeatureModel>{
            "map": 250,
            "area": new GameText("Spirit Village"),
            "world": "Spirited Valley",
            "kind": "portal",
            "name": new GameText("Shimmerfin Deep"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 1,
            "sideRoom": false
        }),
        new AreaFeatureBase(14, <AreaFeatureModel>{
            "map": 300,
            "area": new GameText("Shimmerfin Grove"),
            "world": "Shimmerfin Deep",
            "kind": "portal",
            "name": new GameText("Spirited Valley"),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": 0,
            "sideRoom": false
        })    
]
}
