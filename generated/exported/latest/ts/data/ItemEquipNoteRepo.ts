import { ItemEquipNoteModel } from '../model/itemEquipNoteModel';

export class ItemEquipNoteBase { constructor(public index: number, public data: ItemEquipNoteModel) { } }



export const initItemEquipNoteRepo = () => {
    return [    
        new ItemEquipNoteBase(0, <ItemEquipNoteModel>{
            "item": "Trophy2",
            "note": "You're truly one in a million!",
            "displayName": "Lucky Lad"
        }),
        new ItemEquipNoteBase(1, <ItemEquipNoteModel>{
            "item": "Trophy3",
            "note": "Remember, it's a secret!",
            "displayName": "Club Member"
        }),
        new ItemEquipNoteBase(2, <ItemEquipNoteModel>{
            "item": "EquipmentShirts16",
            "note": "Only Green Spores drop this! Every monster has a unique drop too!",
            "displayName": "Spore Tee"
        }),
        new ItemEquipNoteBase(3, <ItemEquipNoteModel>{
            "item": "Trophy13",
            "note": "Shh, it's still a secret!",
            "displayName": "Club Maestro"
        }),
        new ItemEquipNoteBase(4, <ItemEquipNoteModel>{
            "item": "EquipmentHats76",
            "note": "Oh hey I remember this!! Its from Idle Skilling, loved that game!",
            "displayName": "Funny Hat"
        }),
        new ItemEquipNoteBase(5, <ItemEquipNoteModel>{
            "item": "Timecandy1",
            "note": "This candy will expire soon, so use it!",
            "displayName": "1 HR Time Candy"
        }),
        new ItemEquipNoteBase(6, <ItemEquipNoteModel>{
            "item": "Trophy23",
            "note": "Prisma Bubbles now give 10% higher multipliers, always!",
            "displayName": "Heroic Spirit"
        })    
]
}
