import { DropCountModel } from '../model/dropCountModel';

export class DropCountBase { constructor(public index: number, public data: DropCountModel) { } }



export const initDropCountRepo = () => {
    return [    
        new DropCountBase(0, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 1,
            "expected": 0.5
        }),
        new DropCountBase(1, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 1.5,
            "expected": 0.75
        }),
        new DropCountBase(2, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 2,
            "expected": 1
        }),
        new DropCountBase(3, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 4,
            "expected": 1
        }),
        new DropCountBase(4, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 5,
            "expected": 3
        }),
        new DropCountBase(5, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 7,
            "expected": 4
        }),
        new DropCountBase(6, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 9,
            "expected": 5
        }),
        new DropCountBase(7, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 11,
            "expected": 6
        }),
        new DropCountBase(8, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 13,
            "expected": 7
        }),
        new DropCountBase(9, <DropCountModel>{
            "chance": 1,
            "dropRate": 1,
            "expected": 1
        }),
        new DropCountBase(10, <DropCountModel>{
            "chance": 1,
            "dropRate": 1.5,
            "expected": 1
        }),
        new DropCountBase(11, <DropCountModel>{
            "chance": 1,
            "dropRate": 2,
            "expected": 1
        }),
        new DropCountBase(12, <DropCountModel>{
            "chance": 1,
            "dropRate": 4,
            "expected": 4
        }),
        new DropCountBase(13, <DropCountModel>{
            "chance": 1,
            "dropRate": 5,
            "expected": 5
        }),
        new DropCountBase(14, <DropCountModel>{
            "chance": 1,
            "dropRate": 7,
            "expected": 7
        }),
        new DropCountBase(15, <DropCountModel>{
            "chance": 1,
            "dropRate": 9,
            "expected": 9
        }),
        new DropCountBase(16, <DropCountModel>{
            "chance": 1,
            "dropRate": 11,
            "expected": 11
        }),
        new DropCountBase(17, <DropCountModel>{
            "chance": 1,
            "dropRate": 13,
            "expected": 13
        })    
]
}
