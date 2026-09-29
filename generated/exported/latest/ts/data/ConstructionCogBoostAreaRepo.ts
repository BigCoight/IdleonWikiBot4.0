import { ConstructionCogBoostAreaModel } from '../model/constructionCogBoostAreaModel';

export class ConstructionCogBoostAreaBase { constructor(public index: number, public data: ConstructionCogBoostAreaModel) { } }



export const initConstructionCogBoostAreaRepo = () => {
    return [    
        new ConstructionCogBoostAreaBase(0, <ConstructionCogBoostAreaModel>{
            "index": 0,
            "offsets": [
                [
                    0,
                    1
                ],
                [
                    0,
                    -1
                ],
                [
                    1,
                    0
                ],
                [
                    -1,
                    0
                ]
            ],
            "areaWord": "adjacent"
        }),
        new ConstructionCogBoostAreaBase(1, <ConstructionCogBoostAreaModel>{
            "index": 1,
            "offsets": [
                [
                    1,
                    1
                ],
                [
                    1,
                    -1
                ],
                [
                    -1,
                    -1
                ],
                [
                    -1,
                    1
                ]
            ],
            "areaWord": "diagonal"
        }),
        new ConstructionCogBoostAreaBase(2, <ConstructionCogBoostAreaModel>{
            "index": 2,
            "offsets": [
                [
                    -1,
                    0
                ],
                [
                    -2,
                    0
                ],
                [
                    -1,
                    1
                ],
                [
                    -1,
                    -1
                ],
                [
                    -2,
                    1
                ],
                [
                    -2,
                    -1
                ]
            ],
            "areaWord": "left"
        }),
        new ConstructionCogBoostAreaBase(3, <ConstructionCogBoostAreaModel>{
            "index": 3,
            "offsets": [
                [
                    1,
                    0
                ],
                [
                    2,
                    0
                ],
                [
                    1,
                    1
                ],
                [
                    1,
                    -1
                ],
                [
                    2,
                    1
                ],
                [
                    2,
                    -1
                ]
            ],
            "areaWord": "right"
        }),
        new ConstructionCogBoostAreaBase(4, <ConstructionCogBoostAreaModel>{
            "index": 4,
            "offsets": [
                [
                    0,
                    -1
                ],
                [
                    0,
                    -2
                ],
                [
                    -1,
                    -1
                ],
                [
                    1,
                    -1
                ],
                [
                    -1,
                    -2
                ],
                [
                    1,
                    -2
                ]
            ],
            "areaWord": "up"
        }),
        new ConstructionCogBoostAreaBase(5, <ConstructionCogBoostAreaModel>{
            "index": 5,
            "offsets": [
                [
                    0,
                    1
                ],
                [
                    0,
                    2
                ],
                [
                    1,
                    1
                ],
                [
                    -1,
                    1
                ],
                [
                    1,
                    2
                ],
                [
                    -1,
                    2
                ]
            ],
            "areaWord": "down"
        }),
        new ConstructionCogBoostAreaBase(6, <ConstructionCogBoostAreaModel>{
            "index": 6,
            "offsets": [
                [
                    0,
                    0
                ]
            ],
            "areaWord": undefined
        }),
        new ConstructionCogBoostAreaBase(7, <ConstructionCogBoostAreaModel>{
            "index": 7,
            "offsets": [
                [
                    0,
                    0
                ]
            ],
            "areaWord": undefined
        }),
        new ConstructionCogBoostAreaBase(8, <ConstructionCogBoostAreaModel>{
            "index": 8,
            "offsets": [
                [
                    2,
                    2
                ],
                [
                    2,
                    -2
                ],
                [
                    -2,
                    2
                ],
                [
                    -2,
                    -2
                ]
            ],
            "areaWord": "corners"
        }),
        new ConstructionCogBoostAreaBase(9, <ConstructionCogBoostAreaModel>{
            "index": 9,
            "offsets": [
                [
                    0,
                    1
                ],
                [
                    0,
                    -1
                ],
                [
                    1,
                    0
                ],
                [
                    -1,
                    0
                ]
            ],
            "areaWord": undefined
        }),
        new ConstructionCogBoostAreaBase(10, <ConstructionCogBoostAreaModel>{
            "index": 10,
            "offsets": [
                [
                    0,
                    1
                ],
                [
                    0,
                    -1
                ],
                [
                    1,
                    0
                ],
                [
                    -1,
                    0
                ],
                [
                    1,
                    1
                ],
                [
                    1,
                    -1
                ],
                [
                    -1,
                    -1
                ],
                [
                    -1,
                    1
                ],
                [
                    0,
                    2
                ],
                [
                    0,
                    -2
                ],
                [
                    2,
                    0
                ],
                [
                    -2,
                    0
                ]
            ],
            "areaWord": "around"
        })    
]
}
