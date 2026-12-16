import { LayeredCavernModel } from '../model/layeredCavernModel';

export class LayeredCavernBase { constructor(public index: number, public data: LayeredCavernModel) { } }



export const initLayeredCavernRepo = () => {
    return [    
        new LayeredCavernBase(0, <LayeredCavernModel>{
            "index": 0,
            "efficiency": "Mining_Efficency_needed:",
            "drop": "Motherlode",
            "layer": "LAYER_",
            "shownEfficiency": 0.25
        }),
        new LayeredCavernBase(1, <LayeredCavernModel>{
            "index": 1,
            "efficiency": "Catching_Efficency_needed:",
            "drop": "Bug14",
            "layer": "HIVE_",
            "shownEfficiency": 0.25
        }),
        new LayeredCavernBase(2, <LayeredCavernModel>{
            "index": 2,
            "efficiency": "Choppin'_Efficency_needed:",
            "drop": "MotherlodeTREE",
            "layer": "TRUNK_",
            "shownEfficiency": 0.25
        }),
        new LayeredCavernBase(3, <LayeredCavernModel>{
            "index": 3,
            "efficiency": "Fishing_Efficency_needed:",
            "drop": "MotherlodeFISH",
            "layer": "DEPTH_",
            "shownEfficiency": 0.25
        })    
]
}
