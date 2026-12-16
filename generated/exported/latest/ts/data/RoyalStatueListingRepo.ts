import { RoyalStatueListingModel } from '../model/royalStatueListingModel';

export class RoyalStatueListingBase { constructor(public index: number, public data: RoyalStatueListingModel) { } }



export const initRoyalStatueListingRepo = () => {
    return [    
        new RoyalStatueListingBase(0, <RoyalStatueListingModel>{
            "index": 0,
            "name": "Heracles the Mighty",
            "text": "}千 TOTAL DAMAGE",
            "baseBonus": 200,
            "bonusPerLevel": 15,
            "restoreItem": "RGshard0",
            "restoreChance": 0.04,
            "enchantItem": "RGenh",
            "enchantChance": 0.03333333333333333,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "perTry": 1
        }),
        new RoyalStatueListingBase(1, <RoyalStatueListingModel>{
            "index": 1,
            "name": "Plutus the Prosperous",
            "text": "}千 DROP RATE",
            "baseBonus": 50,
            "bonusPerLevel": 5,
            "restoreItem": "RGshard1",
            "restoreChance": 0.02,
            "enchantItem": "RGenh",
            "enchantChance": 0.025,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "perTry": 1
        }),
        new RoyalStatueListingBase(2, <RoyalStatueListingModel>{
            "index": 2,
            "name": "Ymir the Frostborne",
            "text": "}千 EXTRA KILLS",
            "baseBonus": 30,
            "bonusPerLevel": 3,
            "restoreItem": "RGshard2",
            "restoreChance": 0.01,
            "enchantItem": "RGenh",
            "enchantChance": 0.011111111111111112,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "perTry": 1
        }),
        new RoyalStatueListingBase(3, <RoyalStatueListingModel>{
            "index": 3,
            "name": "Minerva the Resolute",
            "text": "}千 CLASS EXP",
            "baseBonus": 300,
            "bonusPerLevel": 20,
            "restoreItem": "RGshard3",
            "restoreChance": 0.004,
            "enchantItem": "RGenh",
            "enchantChance": 0.00625,
            "enchantRule": "1 / (10 · ceil((25 + 15 · n^2) · max(1, 1 + (L − 1) / 4) / 10))",
            "perTry": 1
        })    
]
}
