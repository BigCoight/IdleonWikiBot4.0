import { ServerReadingModel } from '../model/serverReadingModel';

export class ServerReadingBase { constructor(public index: number, public data: ServerReadingModel) { } }



export const initLeaderboardReadingRepo = () => {
    return [    
        new ServerReadingBase(0, <ServerReadingModel>{
            "lastReadingAt": "2026-12-18T21:58:50Z"
        })    
]
}
