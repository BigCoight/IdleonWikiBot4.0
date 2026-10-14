import { KillroyShopLimitRecordModel } from '../model/killroyShopLimitRecordModel';

export class KillroyShopLimitRecordBase { constructor(public index: number, public data: KillroyShopLimitRecordModel) { } }



export const initKillroyShopLimitRecordFacts = () => {
    return [    
        new KillroyShopLimitRecordBase(0, <KillroyShopLimitRecordModel>{
            "offer": 5,
            "limit": 50,
            "slot": 417
        })    
]
}
