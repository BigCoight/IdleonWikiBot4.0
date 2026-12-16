import { DropCountModel } from '../model/dropCountModel';

export class DropCountBase { constructor(public index: number, public data: DropCountModel) { } }



export const initDropCountFacts = () => {
    return [    
        new DropCountBase(0, <DropCountModel>{
            "dropRate": 1,
            "half": 0.5,
            "whole": 1
        }),
        new DropCountBase(1, <DropCountModel>{
            "dropRate": 1.5,
            "half": 0.75,
            "whole": 1
        }),
        new DropCountBase(2, <DropCountModel>{
            "dropRate": 2,
            "half": 1,
            "whole": 1
        }),
        new DropCountBase(3, <DropCountModel>{
            "dropRate": 2.01,
            "half": 1,
            "whole": 2
        }),
        new DropCountBase(4, <DropCountModel>{
            "dropRate": 2.5,
            "half": 1,
            "whole": 3
        }),
        new DropCountBase(5, <DropCountModel>{
            "dropRate": 3,
            "half": 1,
            "whole": 3
        }),
        new DropCountBase(6, <DropCountModel>{
            "dropRate": 4,
            "half": 1,
            "whole": 4
        }),
        new DropCountBase(7, <DropCountModel>{
            "dropRate": 4.01,
            "half": 2,
            "whole": 4
        }),
        new DropCountBase(8, <DropCountModel>{
            "dropRate": 5,
            "half": 3,
            "whole": 5
        }),
        new DropCountBase(9, <DropCountModel>{
            "dropRate": 7,
            "half": 4,
            "whole": 7
        }),
        new DropCountBase(10, <DropCountModel>{
            "dropRate": 9,
            "half": 5,
            "whole": 9
        }),
        new DropCountBase(11, <DropCountModel>{
            "dropRate": 11,
            "half": 6,
            "whole": 11
        }),
        new DropCountBase(12, <DropCountModel>{
            "dropRate": 13,
            "half": 7,
            "whole": 13
        }),
        new DropCountBase(13, <DropCountModel>{
            "dropRate": 15,
            "half": 8,
            "whole": 15
        }),
        new DropCountBase(14, <DropCountModel>{
            "dropRate": 20,
            "half": 10,
            "whole": 20
        }),
        new DropCountBase(15, <DropCountModel>{
            "dropRate": 50,
            "half": 25,
            "whole": 50
        }),
        new DropCountBase(16, <DropCountModel>{
            "dropRate": 100,
            "half": 50,
            "whole": 100
        }),
        new DropCountBase(17, <DropCountModel>{
            "dropRate": 250,
            "half": 125,
            "whole": 250
        }),
        new DropCountBase(18, <DropCountModel>{
            "dropRate": 500,
            "half": 250,
            "whole": 500
        }),
        new DropCountBase(19, <DropCountModel>{
            "dropRate": 1000,
            "half": 500,
            "whole": 1000
        }),
        new DropCountBase(20, <DropCountModel>{
            "dropRate": 2000,
            "half": 1000,
            "whole": 2000
        }),
        new DropCountBase(21, <DropCountModel>{
            "dropRate": 5000,
            "half": 2500,
            "whole": 5000
        }),
        new DropCountBase(22, <DropCountModel>{
            "dropRate": 10000,
            "half": 5000,
            "whole": 10000
        }),
        new DropCountBase(23, <DropCountModel>{
            "dropRate": 25000,
            "half": 12500,
            "whole": 25000
        }),
        new DropCountBase(24, <DropCountModel>{
            "dropRate": 50000,
            "half": 25000,
            "whole": 50000
        }),
        new DropCountBase(25, <DropCountModel>{
            "dropRate": 100000,
            "half": 50000,
            "whole": 100000
        }),
        new DropCountBase(26, <DropCountModel>{
            "dropRate": 250000,
            "half": 125000,
            "whole": 250000
        }),
        new DropCountBase(27, <DropCountModel>{
            "dropRate": 500000,
            "half": 250000,
            "whole": 500000
        }),
        new DropCountBase(28, <DropCountModel>{
            "dropRate": 1000000,
            "half": 500000,
            "whole": 1000000
        }),
        new DropCountBase(29, <DropCountModel>{
            "dropRate": 2000000,
            "half": 1000000,
            "whole": 2000000
        })    
]
}
