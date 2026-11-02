import { VaultMostModel } from '../model/vaultMostModel';

export class VaultMostBase { constructor(public index: number, public data: VaultMostModel) { } }



export const initVaultMostFacts = () => {
    return [    
        new VaultMostBase(0, <VaultMostModel>{
            "list": 63,
            "adds": 25,
            "shop": 65
        })    
]
}
