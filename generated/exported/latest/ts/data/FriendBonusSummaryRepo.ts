import { FriendBonusSummaryModel } from '../model/friendBonusSummaryModel';
import { FriendShareRowModel } from '../model/friendShareRowModel';

export class FriendBonusSummaryBase { constructor(public index: number, public data: FriendBonusSummaryModel) { } }



export const initFriendBonusSummaryRepo = () => {
    return [    
        new FriendBonusSummaryBase(0, <FriendBonusSummaryModel>{
            "levelCap": 30000,
            "offeredBy": "A_friendBons",
            "shares": [
                {
                    "companion": "Pet1",
                    "percent": 100,
                    "plus": false
                },
                {
                    "companion": "w7a10",
                    "percent": 25,
                    "plus": true
                }
            ]
        })    
]
}
