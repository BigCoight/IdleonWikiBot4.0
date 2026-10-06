import { DropCountModel } from '../model/dropCountModel';

export class DropCountBase { constructor(public index: number, public data: DropCountModel) { } }



export const initDropCountFacts = () => {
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
            "dropRate": 2.01,
            "expected": 1
        }),
        new DropCountBase(4, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 2.5,
            "expected": 1
        }),
        new DropCountBase(5, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 3,
            "expected": 1
        }),
        new DropCountBase(6, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 4,
            "expected": 1
        }),
        new DropCountBase(7, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 4.01,
            "expected": 2
        }),
        new DropCountBase(8, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 5,
            "expected": 3
        }),
        new DropCountBase(9, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 7,
            "expected": 4
        }),
        new DropCountBase(10, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 9,
            "expected": 5
        }),
        new DropCountBase(11, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 11,
            "expected": 6
        }),
        new DropCountBase(12, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 13,
            "expected": 7
        }),
        new DropCountBase(13, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 15,
            "expected": 8
        }),
        new DropCountBase(14, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 20,
            "expected": 10
        }),
        new DropCountBase(15, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 50,
            "expected": 25
        }),
        new DropCountBase(16, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 100,
            "expected": 50
        }),
        new DropCountBase(17, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 250,
            "expected": 125
        }),
        new DropCountBase(18, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 500,
            "expected": 250
        }),
        new DropCountBase(19, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 1000,
            "expected": 500
        }),
        new DropCountBase(20, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 2000,
            "expected": 1000
        }),
        new DropCountBase(21, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 5000,
            "expected": 2500
        }),
        new DropCountBase(22, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 10000,
            "expected": 5000
        }),
        new DropCountBase(23, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 25000,
            "expected": 12500
        }),
        new DropCountBase(24, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 50000,
            "expected": 25000
        }),
        new DropCountBase(25, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 100000,
            "expected": 50000
        }),
        new DropCountBase(26, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 250000,
            "expected": 125000
        }),
        new DropCountBase(27, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 500000,
            "expected": 250000
        }),
        new DropCountBase(28, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 1000000,
            "expected": 500000
        }),
        new DropCountBase(29, <DropCountModel>{
            "chance": 0.5,
            "dropRate": 2000000,
            "expected": 1000000
        }),
        new DropCountBase(30, <DropCountModel>{
            "chance": 1,
            "dropRate": 1,
            "expected": 1
        }),
        new DropCountBase(31, <DropCountModel>{
            "chance": 1,
            "dropRate": 1.5,
            "expected": 1
        }),
        new DropCountBase(32, <DropCountModel>{
            "chance": 1,
            "dropRate": 2,
            "expected": 1
        }),
        new DropCountBase(33, <DropCountModel>{
            "chance": 1,
            "dropRate": 2.01,
            "expected": 2
        }),
        new DropCountBase(34, <DropCountModel>{
            "chance": 1,
            "dropRate": 2.5,
            "expected": 3
        }),
        new DropCountBase(35, <DropCountModel>{
            "chance": 1,
            "dropRate": 3,
            "expected": 3
        }),
        new DropCountBase(36, <DropCountModel>{
            "chance": 1,
            "dropRate": 4,
            "expected": 4
        }),
        new DropCountBase(37, <DropCountModel>{
            "chance": 1,
            "dropRate": 4.01,
            "expected": 4
        }),
        new DropCountBase(38, <DropCountModel>{
            "chance": 1,
            "dropRate": 5,
            "expected": 5
        }),
        new DropCountBase(39, <DropCountModel>{
            "chance": 1,
            "dropRate": 7,
            "expected": 7
        }),
        new DropCountBase(40, <DropCountModel>{
            "chance": 1,
            "dropRate": 9,
            "expected": 9
        }),
        new DropCountBase(41, <DropCountModel>{
            "chance": 1,
            "dropRate": 11,
            "expected": 11
        }),
        new DropCountBase(42, <DropCountModel>{
            "chance": 1,
            "dropRate": 13,
            "expected": 13
        }),
        new DropCountBase(43, <DropCountModel>{
            "chance": 1,
            "dropRate": 15,
            "expected": 15
        }),
        new DropCountBase(44, <DropCountModel>{
            "chance": 1,
            "dropRate": 20,
            "expected": 20
        }),
        new DropCountBase(45, <DropCountModel>{
            "chance": 1,
            "dropRate": 50,
            "expected": 50
        }),
        new DropCountBase(46, <DropCountModel>{
            "chance": 1,
            "dropRate": 100,
            "expected": 100
        }),
        new DropCountBase(47, <DropCountModel>{
            "chance": 1,
            "dropRate": 250,
            "expected": 250
        }),
        new DropCountBase(48, <DropCountModel>{
            "chance": 1,
            "dropRate": 500,
            "expected": 500
        }),
        new DropCountBase(49, <DropCountModel>{
            "chance": 1,
            "dropRate": 1000,
            "expected": 1000
        }),
        new DropCountBase(50, <DropCountModel>{
            "chance": 1,
            "dropRate": 2000,
            "expected": 2000
        }),
        new DropCountBase(51, <DropCountModel>{
            "chance": 1,
            "dropRate": 5000,
            "expected": 5000
        }),
        new DropCountBase(52, <DropCountModel>{
            "chance": 1,
            "dropRate": 10000,
            "expected": 10000
        }),
        new DropCountBase(53, <DropCountModel>{
            "chance": 1,
            "dropRate": 25000,
            "expected": 25000
        }),
        new DropCountBase(54, <DropCountModel>{
            "chance": 1,
            "dropRate": 50000,
            "expected": 50000
        }),
        new DropCountBase(55, <DropCountModel>{
            "chance": 1,
            "dropRate": 100000,
            "expected": 100000
        }),
        new DropCountBase(56, <DropCountModel>{
            "chance": 1,
            "dropRate": 250000,
            "expected": 250000
        }),
        new DropCountBase(57, <DropCountModel>{
            "chance": 1,
            "dropRate": 500000,
            "expected": 500000
        }),
        new DropCountBase(58, <DropCountModel>{
            "chance": 1,
            "dropRate": 1000000,
            "expected": 1000000
        }),
        new DropCountBase(59, <DropCountModel>{
            "chance": 1,
            "dropRate": 2000000,
            "expected": 2000000
        })    
]
}
