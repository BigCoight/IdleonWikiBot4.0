import { AreaFeatureModel } from '../model/areaFeatureModel';
import { GameText } from '../model/gameText';

export class AreaFeatureBase { constructor(public index: number, public data: AreaFeatureModel) { } }



export const initAreaBossRepo = () => {
    return [    
        new AreaFeatureBase(0, <AreaFeatureModel>{
            "map": 29,
            "area": new GameText("End Of The Road"),
            "world": "Blunder Hills",
            "kind": "boss",
            "name": new GameText("Amarok"),
            "id": "wolfA",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(1, <AreaFeatureModel>{
            "map": 66,
            "area": new GameText("Efaunt's Tomb"),
            "world": "Yum-Yum Desert",
            "kind": "boss",
            "name": new GameText("Efaunt"),
            "id": "Boss2A",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(2, <AreaFeatureModel>{
            "map": 114,
            "area": new GameText("Chizoar's Cavern"),
            "world": "Frostbite Tundra",
            "kind": "boss",
            "name": new GameText("Chizoar"),
            "id": "Boss3A",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(3, <AreaFeatureModel>{
            "map": 165,
            "area": new GameText("Enclave a la Troll"),
            "world": "Hyperion Nebula",
            "kind": "boss",
            "name": new GameText("Massive_Troll"),
            "id": "Boss4A",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(4, <AreaFeatureModel>{
            "map": 214,
            "area": new GameText("KattleKruk's Volcano"),
            "world": "Smolderin' Plateau",
            "kind": "boss",
            "name": new GameText("Kattlekruk"),
            "id": "Boss5A",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(5, <AreaFeatureModel>{
            "map": 266,
            "area": new GameText("Emperor's Castle"),
            "world": "Spirited Valley",
            "kind": "boss",
            "name": new GameText("Emperor"),
            "id": "Boss6A",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        })    
]
}
