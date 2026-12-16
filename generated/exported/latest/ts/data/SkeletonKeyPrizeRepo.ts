import { SkeletonKeyPrizeModel } from '../model/skeletonKeyPrizeModel';

export class SkeletonKeyPrizeBase { constructor(public index: number, public data: SkeletonKeyPrizeModel) { } }



export const initSkeletonKeyPrizeRepo = () => {
    return [    
        new SkeletonKeyPrizeBase(0, <SkeletonKeyPrizeModel>{
            "position": 1,
            "quantity": 1,
            "chance": 0.22
        }),
        new SkeletonKeyPrizeBase(1, <SkeletonKeyPrizeModel>{
            "position": 2,
            "quantity": 1,
            "chance": 0.12480000000000001
        }),
        new SkeletonKeyPrizeBase(2, <SkeletonKeyPrizeModel>{
            "position": 3,
            "quantity": 125,
            "chance": 0.4163594499144469
        }),
        new SkeletonKeyPrizeBase(3, <SkeletonKeyPrizeModel>{
            "position": 4,
            "quantity": 250,
            "chance": 0.06191196528974866
        }),
        new SkeletonKeyPrizeBase(4, <SkeletonKeyPrizeModel>{
            "position": 5,
            "quantity": 500,
            "chance": 0.04040043355552835
        }),
        new SkeletonKeyPrizeBase(5, <SkeletonKeyPrizeModel>{
            "position": 6,
            "quantity": 1000,
            "chance": 0.030717739127439456
        }),
        new SkeletonKeyPrizeBase(6, <SkeletonKeyPrizeModel>{
            "position": 7,
            "quantity": 2000,
            "chance": 0.025073894989474158
        }),
        new SkeletonKeyPrizeBase(7, <SkeletonKeyPrizeModel>{
            "position": 8,
            "quantity": 4000,
            "chance": 0.021334016576928263
        }),
        new SkeletonKeyPrizeBase(8, <SkeletonKeyPrizeModel>{
            "position": 9,
            "quantity": 8000,
            "chance": 0.01865460230644611
        }),
        new SkeletonKeyPrizeBase(9, <SkeletonKeyPrizeModel>{
            "position": 10,
            "quantity": 16000,
            "chance": 0.01663081409847167
        }),
        new SkeletonKeyPrizeBase(10, <SkeletonKeyPrizeModel>{
            "position": 11,
            "quantity": 32000,
            "chance": 0.015042653649084829
        }),
        new SkeletonKeyPrizeBase(11, <SkeletonKeyPrizeModel>{
            "position": 12,
            "quantity": 64000,
            "chance": 0.009074430492431602
        })    
]
}
