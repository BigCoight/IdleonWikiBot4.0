import { GameText } from '../model/gameText';
import { VaultRaiseModel } from '../model/vaultRaiseModel';

export class VaultRaiseBase { constructor(public index: number, public data: VaultRaiseModel) { } }



export const initVaultRaiseRepo = () => {
    return [    
        new VaultRaiseBase(0, <VaultRaiseModel>{
            "bundle": "bon_u",
            "bundleCompanion": new GameText("Potluck"),
            "bundleAdds": 10,
            "least": 2,
            "mostShop": 65,
            "mostAdds": 25,
            "unreached": [
                new GameText("Massive_Whirl"),
                new GameText("Rapid_Arrows"),
                new GameText("Dual_Fireballs"),
                new GameText("Straight_to_Storage"),
                new GameText("Card_Retirement"),
                new GameText("Duplicate_Entries")
            ]
        })    
]
}
