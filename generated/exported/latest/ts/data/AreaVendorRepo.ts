import { AreaFeatureModel } from '../model/areaFeatureModel';
import { GameText } from '../model/gameText';

export class AreaFeatureBase { constructor(public index: number, public data: AreaFeatureModel) { } }



export const initAreaVendorRepo = () => {
    return [    
        new AreaFeatureBase(0, <AreaFeatureModel>{
            "map": 0,
            "area": new GameText("Blunder Hills"),
            "world": "Blunder Hills",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(1, <AreaFeatureModel>{
            "map": 27,
            "area": new GameText("Encroaching Forest Villas"),
            "world": "Blunder Hills",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(2, <AreaFeatureModel>{
            "map": 50,
            "area": new GameText("YumYum Grotto"),
            "world": "Yum-Yum Desert",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(3, <AreaFeatureModel>{
            "map": 55,
            "area": new GameText("Faraway Piers"),
            "world": "Yum-Yum Desert",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(4, <AreaFeatureModel>{
            "map": 100,
            "area": new GameText("Frostbite Towndra"),
            "world": "Frostbite Tundra",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(5, <AreaFeatureModel>{
            "map": 150,
            "area": new GameText("Outer World Town"),
            "world": "Hyperion Nebula",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(6, <AreaFeatureModel>{
            "map": 200,
            "area": new GameText("Magma Rivertown"),
            "world": "Smolderin' Plateau",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(7, <AreaFeatureModel>{
            "map": 250,
            "area": new GameText("Spirit Village"),
            "world": "Spirited Valley",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(8, <AreaFeatureModel>{
            "map": 300,
            "area": new GameText("Shimmerfin Grove"),
            "world": "Shimmerfin Deep",
            "kind": "vendor",
            "name": new GameText(""),
            "id": "",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        })    
]
}
