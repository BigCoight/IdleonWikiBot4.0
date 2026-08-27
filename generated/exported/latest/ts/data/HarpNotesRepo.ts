import { HarpNoteModel } from '../model/harpNoteModel';

export class HarpNoteBase { constructor(public index: number, public data: HarpNoteModel) { } }



export const initHarpNotesRepo = () => {
    return [    
        new HarpNoteBase(0, <HarpNoteModel>{
            "index": 0,
            "name": "Crotchet Note"
        }),
        new HarpNoteBase(1, <HarpNoteModel>{
            "index": 1,
            "name": "Natural Note"
        }),
        new HarpNoteBase(2, <HarpNoteModel>{
            "index": 2,
            "name": "Bass Note"
        }),
        new HarpNoteBase(3, <HarpNoteModel>{
            "index": 3,
            "name": "Treble Note"
        }),
        new HarpNoteBase(4, <HarpNoteModel>{
            "index": 4,
            "name": "Eighth Note"
        }),
        new HarpNoteBase(5, <HarpNoteModel>{
            "index": 5,
            "name": "Quaver Note"
        }),
        new HarpNoteBase(6, <HarpNoteModel>{
            "index": 6,
            "name": "Sharp Note"
        }),
        new HarpNoteBase(7, <HarpNoteModel>{
            "index": 7,
            "name": "(F)Clef Note"
        }),
        new HarpNoteBase(8, <HarpNoteModel>{
            "index": 8,
            "name": "(G)Clef Note"
        }),
        new HarpNoteBase(9, <HarpNoteModel>{
            "index": 9,
            "name": "Sixteenth Note"
        })    
]
}
