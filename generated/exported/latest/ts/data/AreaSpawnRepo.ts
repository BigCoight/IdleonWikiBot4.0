import { AreaFeatureModel } from '../model/areaFeatureModel';
import { GameText } from '../model/gameText';

export class AreaFeatureBase { constructor(public index: number, public data: AreaFeatureModel) { } }



export const initAreaSpawnRepo = () => {
    return [    
        new AreaFeatureBase(0, <AreaFeatureModel>{
            "map": 9,
            "area": new GameText("The Office"),
            "world": "Blunder Hills",
            "kind": "miniboss",
            "name": new GameText("Dr_Defecaus"),
            "id": "poopBig",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(1, <AreaFeatureModel>{
            "map": 16,
            "area": new GameText("Jungle Perimeter"),
            "world": "Blunder Hills",
            "kind": "miniboss",
            "name": new GameText("Glunko_The_Massive"),
            "id": "slimeB",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(2, <AreaFeatureModel>{
            "map": 17,
            "area": new GameText("Birch Enclave"),
            "world": "Blunder Hills",
            "kind": "miniboss",
            "name": new GameText("Baba_Yaga"),
            "id": "babayaga",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(3, <AreaFeatureModel>{
            "map": 69,
            "area": new GameText("Mummy Memorial"),
            "world": "Yum-Yum Desert",
            "kind": "miniboss",
            "name": new GameText("King_Doot"),
            "id": "babaMummy",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(4, <AreaFeatureModel>{
            "map": 119,
            "area": new GameText("Igloo's Basement"),
            "world": "Frostbite Tundra",
            "kind": "fishing",
            "name": new GameText("Small_Fish"),
            "id": "FishSmall",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(5, <AreaFeatureModel>{
            "map": 203,
            "area": new GameText("The Killer Roundabout"),
            "world": "Smolderin' Plateau",
            "kind": "miniboss",
            "name": new GameText("Domeo_Magmus"),
            "id": "mini5a",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(6, <AreaFeatureModel>{
            "map": 72,
            "area": new GameText("YumYum Islands"),
            "world": "Yum-Yum Desert",
            "kind": "fishing",
            "name": new GameText("Large_Fish"),
            "id": "FishBig",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(7, <AreaFeatureModel>{
            "map": 120,
            "area": new GameText("Equinox Valley"),
            "world": "Frostbite Tundra",
            "kind": "fishing",
            "name": new GameText("Small_Fish"),
            "id": "FishSmall",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(8, <AreaFeatureModel>{
            "map": 258,
            "area": new GameText("Troll Broodnest"),
            "world": "Spirited Valley",
            "kind": "miniboss",
            "name": new GameText("Demented_Spiritlord"),
            "id": "mini6a",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(9, <AreaFeatureModel>{
            "map": 216,
            "area": new GameText("The Hole"),
            "world": "Smolderin' Plateau",
            "kind": "fishing",
            "name": new GameText("Trench_Fish"),
            "id": "MotherlodeFISH",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(10, <AreaFeatureModel>{
            "map": 216,
            "area": new GameText("The Hole"),
            "world": "Smolderin' Plateau",
            "kind": "enemy",
            "name": new GameText("Gloomie_Mushroom"),
            "id": "caveB",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(11, <AreaFeatureModel>{
            "map": 216,
            "area": new GameText("The Hole"),
            "world": "Smolderin' Plateau",
            "kind": "enemy",
            "name": new GameText("Ancient_Golem"),
            "id": "caveC",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(12, <AreaFeatureModel>{
            "map": 216,
            "area": new GameText("The Hole"),
            "world": "Smolderin' Plateau",
            "kind": "enemy",
            "name": new GameText("Crystal_Glunko"),
            "id": "caveD",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(13, <AreaFeatureModel>{
            "map": 43,
            "area": new GameText("The Royal Castle"),
            "world": "Blunder Hills",
            "kind": "enemy",
            "name": new GameText("Verminous"),
            "id": "fm_rat",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(14, <AreaFeatureModel>{
            "map": 151,
            "area": new GameText("Spaceway Raceway"),
            "world": "Hyperion Nebula",
            "kind": "miniboss",
            "name": new GameText("Mutated_Mush"),
            "id": "mini4a",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(15, <AreaFeatureModel>{
            "map": 52,
            "area": new GameText("The Mimic Hole"),
            "world": "Yum-Yum Desert",
            "kind": "miniboss",
            "name": new GameText("Biggie_Hours"),
            "id": "babaHour",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(16, <AreaFeatureModel>{
            "map": 105,
            "area": new GameText("Refrigeration Station"),
            "world": "Frostbite Tundra",
            "kind": "miniboss",
            "name": new GameText("Dilapidated_Slush"),
            "id": "mini3a",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        }),
        new AreaFeatureBase(17, <AreaFeatureModel>{
            "map": 216,
            "area": new GameText("The Hole"),
            "world": "Smolderin' Plateau",
            "kind": "enemy",
            "name": new GameText("Demon_Hound"),
            "id": "caveA",
            "skill": "",
            "drop": undefined,
            "exit": undefined,
            "sideRoom": false
        })    
]
}
