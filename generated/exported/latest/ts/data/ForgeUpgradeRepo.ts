import { ForgeUpgradeModel } from '../model/forgeUpgradeModel';

export class ForgeUpgradeBase { constructor(public index: number, public data: ForgeUpgradeModel) { } }



export const initForgeUpgradeRepo = () => {
    return [    
        new ForgeUpgradeBase(0, <ForgeUpgradeModel>{
            "index": 0,
            "maxLevel": 16
        }),
        new ForgeUpgradeBase(1, <ForgeUpgradeModel>{
            "index": 1,
            "maxLevel": 50
        }),
        new ForgeUpgradeBase(2, <ForgeUpgradeModel>{
            "index": 2,
            "maxLevel": 90
        }),
        new ForgeUpgradeBase(3, <ForgeUpgradeModel>{
            "index": 3,
            "maxLevel": 85
        }),
        new ForgeUpgradeBase(4, <ForgeUpgradeModel>{
            "index": 4,
            "maxLevel": 75
        }),
        new ForgeUpgradeBase(5, <ForgeUpgradeModel>{
            "index": 5,
            "maxLevel": 60
        })    
]
}
