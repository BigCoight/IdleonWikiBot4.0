import { ResourceFundTabsModel } from '../model/resourceFundTabsModel';

export class ResourceFundTabsBase { constructor(public index: number, public data: ResourceFundTabsModel) { } }



export const initResourceFundTabsFacts = () => {
    return [    
        new ResourceFundTabsBase(0, <ResourceFundTabsModel>{
            "last": 4,
            "closed": [
                1,
                2,
                3
            ]
        })    
]
}
