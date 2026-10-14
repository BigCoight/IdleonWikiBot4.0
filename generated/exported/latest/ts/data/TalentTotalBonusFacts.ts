import { TalentTotalBonusModel } from '../model/talentTotalBonusModel';

export class TalentTotalBonusBase { constructor(public index: number, public data: TalentTotalBonusModel) { } }



export const initTalentTotalBonusFacts = () => {
    return [    
        new TalentTotalBonusBase(0, <TalentTotalBonusModel>{
            "talent": 58,
            "scale": "steps",
            "per": 5
        }),
        new TalentTotalBonusBase(1, <TalentTotalBonusModel>{
            "talent": 86,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(2, <TalentTotalBonusModel>{
            "talent": 101,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(3, <TalentTotalBonusModel>{
            "talent": 103,
            "scale": "linear",
            "per": 10
        }),
        new TalentTotalBonusBase(4, <TalentTotalBonusModel>{
            "talent": 125,
            "scale": "linear",
            "per": 1
        }),
        new TalentTotalBonusBase(5, <TalentTotalBonusModel>{
            "talent": 131,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(6, <TalentTotalBonusModel>{
            "talent": 140,
            "scale": "steps",
            "per": 10
        }),
        new TalentTotalBonusBase(7, <TalentTotalBonusModel>{
            "talent": 141,
            "scale": "linear",
            "per": 1000
        }),
        new TalentTotalBonusBase(8, <TalentTotalBonusModel>{
            "talent": 170,
            "scale": "steps",
            "per": 10
        }),
        new TalentTotalBonusBase(9, <TalentTotalBonusModel>{
            "talent": 177,
            "scale": "linear",
            "per": undefined
        }),
        new TalentTotalBonusBase(10, <TalentTotalBonusModel>{
            "talent": 178,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(11, <TalentTotalBonusModel>{
            "talent": 200,
            "scale": "linear",
            "per": 100
        }),
        new TalentTotalBonusBase(12, <TalentTotalBonusModel>{
            "talent": 201,
            "scale": "linear",
            "per": 100
        }),
        new TalentTotalBonusBase(13, <TalentTotalBonusModel>{
            "talent": 202,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(14, <TalentTotalBonusModel>{
            "talent": 208,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(15, <TalentTotalBonusModel>{
            "talent": 209,
            "scale": "linear",
            "per": 1
        }),
        new TalentTotalBonusBase(16, <TalentTotalBonusModel>{
            "talent": 235,
            "scale": "linear",
            "per": 1
        }),
        new TalentTotalBonusBase(17, <TalentTotalBonusModel>{
            "talent": 239,
            "scale": "linear",
            "per": 1
        }),
        new TalentTotalBonusBase(18, <TalentTotalBonusModel>{
            "talent": 284,
            "scale": "linear",
            "per": 10
        }),
        new TalentTotalBonusBase(19, <TalentTotalBonusModel>{
            "talent": 290,
            "scale": "linear",
            "per": 15
        }),
        new TalentTotalBonusBase(20, <TalentTotalBonusModel>{
            "talent": 295,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(21, <TalentTotalBonusModel>{
            "talent": 305,
            "scale": "linear",
            "per": 50
        }),
        new TalentTotalBonusBase(22, <TalentTotalBonusModel>{
            "talent": 311,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(23, <TalentTotalBonusModel>{
            "talent": 320,
            "scale": "steps",
            "per": 10
        }),
        new TalentTotalBonusBase(24, <TalentTotalBonusModel>{
            "talent": 328,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(25, <TalentTotalBonusModel>{
            "talent": 365,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(26, <TalentTotalBonusModel>{
            "talent": 366,
            "scale": "linear",
            "per": 1000
        }),
        new TalentTotalBonusBase(27, <TalentTotalBonusModel>{
            "talent": 425,
            "scale": "linear",
            "per": 100
        }),
        new TalentTotalBonusBase(28, <TalentTotalBonusModel>{
            "talent": 426,
            "scale": "linear",
            "per": 100
        }),
        new TalentTotalBonusBase(29, <TalentTotalBonusModel>{
            "talent": 427,
            "scale": "steps",
            "per": 25
        }),
        new TalentTotalBonusBase(30, <TalentTotalBonusModel>{
            "talent": 433,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(31, <TalentTotalBonusModel>{
            "talent": 434,
            "scale": "power",
            "per": undefined
        }),
        new TalentTotalBonusBase(32, <TalentTotalBonusModel>{
            "talent": 446,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(33, <TalentTotalBonusModel>{
            "talent": 461,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(34, <TalentTotalBonusModel>{
            "talent": 463,
            "scale": "linear",
            "per": 25
        }),
        new TalentTotalBonusBase(35, <TalentTotalBonusModel>{
            "talent": 470,
            "scale": "linear",
            "per": 10
        }),
        new TalentTotalBonusBase(36, <TalentTotalBonusModel>{
            "talent": 476,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(37, <TalentTotalBonusModel>{
            "talent": 485,
            "scale": "linear",
            "per": 1
        }),
        new TalentTotalBonusBase(38, <TalentTotalBonusModel>{
            "talent": 500,
            "scale": "steps",
            "per": 10
        }),
        new TalentTotalBonusBase(39, <TalentTotalBonusModel>{
            "talent": 507,
            "scale": "steps",
            "per": 1
        }),
        new TalentTotalBonusBase(40, <TalentTotalBonusModel>{
            "talent": 508,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(41, <TalentTotalBonusModel>{
            "talent": 530,
            "scale": "steps",
            "per": 10
        }),
        new TalentTotalBonusBase(42, <TalentTotalBonusModel>{
            "talent": 531,
            "scale": "linear",
            "per": 1000
        }),
        new TalentTotalBonusBase(43, <TalentTotalBonusModel>{
            "talent": 590,
            "scale": "linear",
            "per": 100
        }),
        new TalentTotalBonusBase(44, <TalentTotalBonusModel>{
            "talent": 591,
            "scale": "linear",
            "per": 100
        }),
        new TalentTotalBonusBase(45, <TalentTotalBonusModel>{
            "talent": 592,
            "scale": "steps",
            "per": 10
        }),
        new TalentTotalBonusBase(46, <TalentTotalBonusModel>{
            "talent": 598,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(47, <TalentTotalBonusModel>{
            "talent": 638,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(48, <TalentTotalBonusModel>{
            "talent": 643,
            "scale": "linear",
            "per": 1
        }),
        new TalentTotalBonusBase(49, <TalentTotalBonusModel>{
            "talent": 644,
            "scale": "linear",
            "per": 10
        }),
        new TalentTotalBonusBase(50, <TalentTotalBonusModel>{
            "talent": 649,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(51, <TalentTotalBonusModel>{
            "talent": 653,
            "scale": "log10",
            "per": undefined
        }),
        new TalentTotalBonusBase(52, <TalentTotalBonusModel>{
            "talent": 654,
            "scale": "linear",
            "per": undefined
        }),
        new TalentTotalBonusBase(53, <TalentTotalBonusModel>{
            "talent": 655,
            "scale": "linear",
            "per": undefined
        })    
]
}
