import { GameText } from '../model/gameText';
import { ItemEquipNoteModel } from '../model/itemEquipNoteModel';

export class ItemEquipNoteBase { constructor(public index: number, public data: ItemEquipNoteModel) { } }



export const initItemEquipNoteRepo = () => {
    return [    
        new ItemEquipNoteBase(0, <ItemEquipNoteModel>{
            "item": "Trophy2",
            "note": new GameText("You're_truly_one_in_a_million!"),
            "displayName": new GameText("Lucky_Lad")
        }),
        new ItemEquipNoteBase(1, <ItemEquipNoteModel>{
            "item": "Trophy3",
            "note": new GameText("Remember,_it's_a_secret!"),
            "displayName": new GameText("Club_Member")
        }),
        new ItemEquipNoteBase(2, <ItemEquipNoteModel>{
            "item": "EquipmentShirts16",
            "note": new GameText("Only_Green_Spores_drop_this!_Every_monster_has_a_unique_drop_too!"),
            "displayName": new GameText("Spore_Tee")
        }),
        new ItemEquipNoteBase(3, <ItemEquipNoteModel>{
            "item": "Trophy13",
            "note": new GameText("Shh,_it's_still_a_secret!"),
            "displayName": new GameText("Club_Maestro")
        }),
        new ItemEquipNoteBase(4, <ItemEquipNoteModel>{
            "item": "EquipmentHats76",
            "note": new GameText("Oh_hey_I_remember_this!!_Its_from_Idle_Skilling,_loved_that_game!"),
            "displayName": new GameText("Funny_Hat")
        }),
        new ItemEquipNoteBase(5, <ItemEquipNoteModel>{
            "item": "Timecandy1",
            "note": new GameText("This_candy_will_expire_soon,_so_use_it!"),
            "displayName": new GameText("1_HR_Time_Candy")
        }),
        new ItemEquipNoteBase(6, <ItemEquipNoteModel>{
            "item": "Trophy23",
            "note": new GameText("Prisma_Bubbles_now_give_10%_higher_multipliers,_always!"),
            "displayName": new GameText("Heroic_Spirit")
        })    
]
}
