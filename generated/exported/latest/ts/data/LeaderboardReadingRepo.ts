import { ServerReadingModel } from '../model/serverReadingModel';

export class ServerReadingBase { constructor(public index: number, public data: ServerReadingModel) { } }



export const initLeaderboardReadingRepo = () => {
    return [    
        new ServerReadingBase(0, <ServerReadingModel>{
            "lastReadingAt": "2026-12-13T21:35:17Z"
        })    
]
}
