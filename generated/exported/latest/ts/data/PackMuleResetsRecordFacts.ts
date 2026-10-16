import { PackMuleResetsRecordModel } from '../model/packMuleResetsRecordModel';

export class PackMuleResetsRecordBase { constructor(public index: number, public data: PackMuleResetsRecordModel) { } }



export const initPackMuleResetsRecordFacts = () => {
    return [    
        new PackMuleResetsRecordBase(0, <PackMuleResetsRecordModel>{
            "handlers": [
                "ActorEvents_116._event_STORAGECHEST",
                "ActorEvents_201._event_AnvilProdCFShold",
                "ActorEvents_201._event_ClickQuickCraft",
                "ActorEvents_44._customEvent_ItemPickupInTheFirstPlace"
            ]
        })    
]
}
