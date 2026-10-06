import { LabBoardModel } from '../model/labBoardModel';
import { LabRingModel } from '../model/labRingModel';

export class LabBoardBase { constructor(public index: number, public data: LabBoardModel) { } }



export const initLabBoardFacts = () => {
    return [    
        new LabBoardBase(0, <LabBoardModel>{
            "nodeRanges": {
                "13": 80,
                "8": 80
            },
            "jewelRanges": {
                "9": 80,
                "19": 80,
                "21": 100,
                "22": 100,
                "23": 100
            },
            "baseRange": 80,
            "ring": {
                "jewel": 5,
                "radius": 150,
                "width": 3,
                "colour": "#0099cc"
            },
            "nodeFrame": 38,
            "nodeInset": 6,
            "jewelOffset": 34,
            "backgroundY": 58,
            "prismY": 205
        })    
]
}
