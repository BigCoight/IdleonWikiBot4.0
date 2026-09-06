import { CompanionBundleModel } from '../model/companionBundleModel';

export class CompanionBundleBase { constructor(public index: number, public data: CompanionBundleModel) { } }



export const initCompanionBundleRepo = () => {
    return [    
        new CompanionBundleBase(0, <CompanionBundleModel>{
            "member": 143,
            "bundle": "bon_s"
        }),
        new CompanionBundleBase(1, <CompanionBundleModel>{
            "member": 155,
            "bundle": "bon_t"
        }),
        new CompanionBundleBase(2, <CompanionBundleModel>{
            "member": 51,
            "bundle": "bon_p"
        }),
        new CompanionBundleBase(3, <CompanionBundleModel>{
            "member": 49,
            "bundle": "bon_l"
        }),
        new CompanionBundleBase(4, <CompanionBundleModel>{
            "member": 32,
            "bundle": "bon_i"
        }),
        new CompanionBundleBase(5, <CompanionBundleModel>{
            "member": 33,
            "bundle": "bon_k"
        }),
        new CompanionBundleBase(6, <CompanionBundleModel>{
            "member": 34,
            "bundle": "bon_m"
        }),
        new CompanionBundleBase(7, <CompanionBundleModel>{
            "member": 35,
            "bundle": "bon_o"
        }),
        new CompanionBundleBase(8, <CompanionBundleModel>{
            "member": 36,
            "bundle": "bon_n"
        }),
        new CompanionBundleBase(9, <CompanionBundleModel>{
            "member": 27,
            "bundle": "bon_f"
        }),
        new CompanionBundleBase(10, <CompanionBundleModel>{
            "member": 24,
            "bundle": "bon_c"
        }),
        new CompanionBundleBase(11, <CompanionBundleModel>{
            "member": 25,
            "bundle": "bon_d"
        }),
        new CompanionBundleBase(12, <CompanionBundleModel>{
            "member": 26,
            "bundle": "bon_e"
        }),
        new CompanionBundleBase(13, <CompanionBundleModel>{
            "member": 159,
            "bundle": "bon_u"
        }),
        new CompanionBundleBase(14, <CompanionBundleModel>{
            "member": 145,
            "bundle": "bon_v"
        }),
        new CompanionBundleBase(15, <CompanionBundleModel>{
            "member": 162,
            "bundle": "ban_a"
        }),
        new CompanionBundleBase(16, <CompanionBundleModel>{
            "member": 163,
            "bundle": "ban_b"
        }),
        new CompanionBundleBase(17, <CompanionBundleModel>{
            "member": 135,
            "bundle": "ban_c"
        }),
        new CompanionBundleBase(18, <CompanionBundleModel>{
            "member": 87,
            "bundle": "ban_d"
        })    
]
}
