import { FlairScreenRowModel } from '../model/flairScreenRowModel';

export class FlairScreenRowBase { constructor(public index: number, public data: FlairScreenRowModel) { } }



export const initFlairScreenRepo = () => {
    return [    
        new FlairScreenRowBase(0, <FlairScreenRowModel>{
            "multis": [
                7,
                15,
                25,
                33
            ],
            "unlockedBy": "Statue Flair"
        })    
]
}
