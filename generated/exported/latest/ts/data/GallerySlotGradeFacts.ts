import { GallerySlotGradeModel } from '../model/gallerySlotGradeModel';

export class GallerySlotGradeBase { constructor(public index: number, public data: GallerySlotGradeModel) { } }



export const initGallerySlotGradeFacts = () => {
    return [    
        new GallerySlotGradeBase(0, <GallerySlotGradeModel>{
            "grade": 0,
            "podiumLevel": undefined,
            "multiplier": 0.3
        }),
        new GallerySlotGradeBase(1, <GallerySlotGradeModel>{
            "grade": 1,
            "podiumLevel": undefined,
            "multiplier": 1
        }),
        new GallerySlotGradeBase(2, <GallerySlotGradeModel>{
            "grade": 2,
            "podiumLevel": 2,
            "multiplier": 1.5
        }),
        new GallerySlotGradeBase(3, <GallerySlotGradeModel>{
            "grade": 3,
            "podiumLevel": 3,
            "multiplier": 2
        }),
        new GallerySlotGradeBase(4, <GallerySlotGradeModel>{
            "grade": 4,
            "podiumLevel": 4,
            "multiplier": 2.5
        })    
]
}
