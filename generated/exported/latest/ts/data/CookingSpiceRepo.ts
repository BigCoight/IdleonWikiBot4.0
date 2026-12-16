import { CookingSpiceModel } from '../model/cookingSpiceModel';
import { GameText } from '../model/gameText';

export class CookingSpiceBase { constructor(public index: number, public data: CookingSpiceModel) { } }



export const initCookingSpiceRepo = () => {
    return [    
        new CookingSpiceBase(0, <CookingSpiceModel>{
            "index": 0,
            "territory": 0,
            "fight": new GameText("The_Grass_Gang"),
            "meal": 0
        }),
        new CookingSpiceBase(1, <CookingSpiceModel>{
            "index": 1,
            "territory": 1,
            "fight": new GameText("The_Carrot_Crew"),
            "meal": 3
        }),
        new CookingSpiceBase(2, <CookingSpiceModel>{
            "index": 2,
            "territory": 2,
            "fight": new GameText("Big_Boy_Plank_and_the_Gs"),
            "meal": 5
        }),
        new CookingSpiceBase(3, <CookingSpiceModel>{
            "index": 3,
            "territory": 3,
            "fight": new GameText("Branchial_Heirarchy"),
            "meal": 8
        }),
        new CookingSpiceBase(4, <CookingSpiceModel>{
            "index": 4,
            "territory": 4,
            "fight": new GameText("Dr._Def,_phD_MD"),
            "meal": 10
        }),
        new CookingSpiceBase(5, <CookingSpiceModel>{
            "index": 5,
            "territory": 5,
            "fight": new GameText("Confetti_Cake_Brigade"),
            "meal": 13
        }),
        new CookingSpiceBase(6, <CookingSpiceModel>{
            "index": 6,
            "territory": 6,
            "fight": new GameText("The_Giant_Grumblo"),
            "meal": 15
        }),
        new CookingSpiceBase(7, <CookingSpiceModel>{
            "index": 7,
            "territory": 7,
            "fight": new GameText("The_Beach_Boys"),
            "meal": 19
        }),
        new CookingSpiceBase(8, <CookingSpiceModel>{
            "index": 8,
            "territory": 8,
            "fight": new GameText("The_Sands_of_Time"),
            "meal": 20
        }),
        new CookingSpiceBase(9, <CookingSpiceModel>{
            "index": 9,
            "territory": 9,
            "fight": new GameText("The_Dungeoneering_Duo"),
            "meal": 23
        }),
        new CookingSpiceBase(10, <CookingSpiceModel>{
            "index": 10,
            "territory": 10,
            "fight": new GameText("The_Stray_Flock"),
            "meal": 27
        }),
        new CookingSpiceBase(11, <CookingSpiceModel>{
            "index": 11,
            "territory": 11,
            "fight": new GameText("The_Permafrost_Brothers"),
            "meal": 31
        }),
        new CookingSpiceBase(12, <CookingSpiceModel>{
            "index": 12,
            "territory": 12,
            "fight": new GameText("The_Coolest_Beats"),
            "meal": 33
        }),
        new CookingSpiceBase(13, <CookingSpiceModel>{
            "index": 13,
            "territory": 13,
            "fight": new GameText("The_Cursed_Shepherd_Boy"),
            "meal": 37
        }),
        new CookingSpiceBase(14, <CookingSpiceModel>{
            "index": 14,
            "territory": 15,
            "fight": new GameText("The_Blue_Jeans_Group"),
            "meal": 41
        }),
        new CookingSpiceBase(15, <CookingSpiceModel>{
            "index": 15,
            "territory": 16,
            "fight": new GameText("The_Big_Fissure_Wurm"),
            "meal": 45
        }),
        new CookingSpiceBase(16, <CookingSpiceModel>{
            "index": 16,
            "territory": 17,
            "fight": new GameText("Calamity_Clammies"),
            "meal": 48
        }),
        new CookingSpiceBase(17, <CookingSpiceModel>{
            "index": 17,
            "territory": 18,
            "fight": new GameText("The_Suggma_Ballers"),
            "meal": 50
        }),
        new CookingSpiceBase(18, <CookingSpiceModel>{
            "index": 18,
            "territory": 19,
            "fight": new GameText("The_Juicer_Gang"),
            "meal": 53
        }),
        new CookingSpiceBase(19, <CookingSpiceModel>{
            "index": 19,
            "territory": 20,
            "fight": new GameText("The_Ultrawurm_et_All"),
            "meal": 56
        }),
        new CookingSpiceBase(20, <CookingSpiceModel>{
            "index": 20,
            "territory": 21,
            "fight": new GameText("The_Dihydrogen_Monoxiders"),
            "meal": 58
        }),
        new CookingSpiceBase(21, <CookingSpiceModel>{
            "index": 21,
            "territory": 22,
            "fight": new GameText("Mama_Mia_and_the_Babbies"),
            "meal": 60
        }),
        new CookingSpiceBase(22, <CookingSpiceModel>{
            "index": 22,
            "territory": 23,
            "fight": new GameText("Mr_Johnson's_Pottery_Class"),
            "meal": 63
        }),
        new CookingSpiceBase(23, <CookingSpiceModel>{
            "index": 23,
            "territory": 24,
            "fight": new GameText("Green_Eggs_and_BLAM"),
            "meal": 66
        }),
        new CookingSpiceBase(24, <CookingSpiceModel>{
            "index": 24,
            "territory": 25,
            "fight": new GameText("The_Doodling_School"),
            "meal": 70
        }),
        new CookingSpiceBase(25, <CookingSpiceModel>{
            "index": 25,
            "territory": 26,
            "fight": new GameText("The_Koi_Gee_Biv_Crew"),
            "meal": 73
        })    
]
}
