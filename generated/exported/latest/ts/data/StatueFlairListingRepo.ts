import { FlairCostModel } from '../model/flairCostModel';
import { StatueFlairListingModel } from '../model/statueFlairListingModel';

export class StatueFlairListingBase { constructor(public index: number, public data: StatueFlairListingModel) { } }



export const initStatueFlairListingRepo = () => {
    return [    
        new StatueFlairListingBase(0, <StatueFlairListingModel>{
            "position": 1,
            "statue": "EquipmentStatues1",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 10
                },
                {
                    "cost": 50
                },
                {
                    "cost": 250
                },
                {
                    "cost": 1250
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(1, <StatueFlairListingModel>{
            "position": 2,
            "statue": "EquipmentStatues2",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 20
                },
                {
                    "cost": 100
                },
                {
                    "cost": 500
                },
                {
                    "cost": 2500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(2, <StatueFlairListingModel>{
            "position": 3,
            "statue": "EquipmentStatues3",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 30
                },
                {
                    "cost": 150
                },
                {
                    "cost": 750
                },
                {
                    "cost": 3750
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(3, <StatueFlairListingModel>{
            "position": 4,
            "statue": "EquipmentStatues4",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 40
                },
                {
                    "cost": 200
                },
                {
                    "cost": 1000
                },
                {
                    "cost": 5000
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(4, <StatueFlairListingModel>{
            "position": 5,
            "statue": "EquipmentStatues5",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 50
                },
                {
                    "cost": 250
                },
                {
                    "cost": 1250
                },
                {
                    "cost": 6250
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(5, <StatueFlairListingModel>{
            "position": 6,
            "statue": "EquipmentStatues6",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 60
                },
                {
                    "cost": 300
                },
                {
                    "cost": 1500
                },
                {
                    "cost": 7500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(6, <StatueFlairListingModel>{
            "position": 7,
            "statue": "EquipmentStatues7",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 70
                },
                {
                    "cost": 350
                },
                {
                    "cost": 1750
                },
                {
                    "cost": 8750
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(7, <StatueFlairListingModel>{
            "position": 8,
            "statue": "EquipmentStatues8",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 80
                },
                {
                    "cost": 400
                },
                {
                    "cost": 2000
                },
                {
                    "cost": 10000
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(8, <StatueFlairListingModel>{
            "position": 9,
            "statue": "EquipmentStatues9",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 90
                },
                {
                    "cost": 450
                },
                {
                    "cost": 2250
                },
                {
                    "cost": 11250
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(9, <StatueFlairListingModel>{
            "position": 10,
            "statue": "EquipmentStatues10",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 100
                },
                {
                    "cost": 500
                },
                {
                    "cost": 2500
                },
                {
                    "cost": 12500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(10, <StatueFlairListingModel>{
            "position": 11,
            "statue": "EquipmentStatues11",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 110
                },
                {
                    "cost": 550
                },
                {
                    "cost": 2750
                },
                {
                    "cost": 13750
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(11, <StatueFlairListingModel>{
            "position": 12,
            "statue": "EquipmentStatues12",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 120
                },
                {
                    "cost": 600
                },
                {
                    "cost": 3000
                },
                {
                    "cost": 15000
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(12, <StatueFlairListingModel>{
            "position": 13,
            "statue": "EquipmentStatues13",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 130
                },
                {
                    "cost": 650
                },
                {
                    "cost": 3250
                },
                {
                    "cost": 16250
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(13, <StatueFlairListingModel>{
            "position": 14,
            "statue": "EquipmentStatues14",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 140
                },
                {
                    "cost": 700
                },
                {
                    "cost": 3500
                },
                {
                    "cost": 17500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(14, <StatueFlairListingModel>{
            "position": 15,
            "statue": "EquipmentStatues15",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 150
                },
                {
                    "cost": 750
                },
                {
                    "cost": 3750
                },
                {
                    "cost": 18750
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(15, <StatueFlairListingModel>{
            "position": 16,
            "statue": "EquipmentStatues16",
            "marble": "RGshard2",
            "costs": [
                {
                    "cost": 160
                },
                {
                    "cost": 800
                },
                {
                    "cost": 4000
                },
                {
                    "cost": 20000
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(16, <StatueFlairListingModel>{
            "position": 17,
            "statue": "EquipmentStatues17",
            "marble": "RGshard2",
            "costs": [
                {
                    "cost": 170
                },
                {
                    "cost": 850
                },
                {
                    "cost": 4250
                },
                {
                    "cost": 21250
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(17, <StatueFlairListingModel>{
            "position": 18,
            "statue": "EquipmentStatues18",
            "marble": "RGshard2",
            "costs": [
                {
                    "cost": 180
                },
                {
                    "cost": 900
                },
                {
                    "cost": 4500
                },
                {
                    "cost": 22500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(18, <StatueFlairListingModel>{
            "position": 19,
            "statue": "EquipmentStatues19",
            "marble": "RGshard2",
            "costs": [
                {
                    "cost": 190
                },
                {
                    "cost": 950
                },
                {
                    "cost": 4750
                },
                {
                    "cost": 23750
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(19, <StatueFlairListingModel>{
            "position": 20,
            "statue": "EquipmentStatues20",
            "marble": "RGshard1",
            "costs": [
                {
                    "cost": 200
                },
                {
                    "cost": 1000
                },
                {
                    "cost": 5000
                },
                {
                    "cost": 25000
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(20, <StatueFlairListingModel>{
            "position": 21,
            "statue": "EquipmentStatues21",
            "marble": "RGshard3",
            "costs": [
                {
                    "cost": 210
                },
                {
                    "cost": 1050
                },
                {
                    "cost": 5250
                },
                {
                    "cost": 26250
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(21, <StatueFlairListingModel>{
            "position": 22,
            "statue": "EquipmentStatues22",
            "marble": "RGshard3",
            "costs": [
                {
                    "cost": 220
                },
                {
                    "cost": 1100
                },
                {
                    "cost": 5500
                },
                {
                    "cost": 27500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(22, <StatueFlairListingModel>{
            "position": 23,
            "statue": "EquipmentStatues23",
            "marble": "RGshard0",
            "costs": [
                {
                    "cost": 230
                },
                {
                    "cost": 1150
                },
                {
                    "cost": 5750
                },
                {
                    "cost": 28750
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        }),
        new StatueFlairListingBase(23, <StatueFlairListingModel>{
            "position": 24,
            "statue": "EquipmentStatues30",
            "marble": "RGshard3",
            "costs": [
                {
                    "cost": 300
                },
                {
                    "cost": 1500
                },
                {
                    "cost": 7500
                },
                {
                    "cost": 37500
                }
            ],
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        })    
]
}
