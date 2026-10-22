import { DivinityOfferingCostModel } from '../model/divinityOfferingCostModel';

export class DivinityOfferingCostBase { constructor(public index: number, public data: DivinityOfferingCostModel) { } }



export const initDivinityOfferingCostRepo = () => {
    return [    
        new DivinityOfferingCostBase(0, <DivinityOfferingCostModel>{
            "divinesPleased": 0,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1,
                5,
                10,
                25,
                49,
                97
            ]
        }),
        new DivinityOfferingCostBase(1, <DivinityOfferingCostModel>{
            "divinesPleased": 1,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                4,
                18,
                36,
                90,
                180,
                359
            ]
        }),
        new DivinityOfferingCostBase(2, <DivinityOfferingCostModel>{
            "divinesPleased": 2,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                16,
                79,
                157,
                393,
                785,
                1569
            ]
        }),
        new DivinityOfferingCostBase(3, <DivinityOfferingCostModel>{
            "divinesPleased": 3,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                87,
                432,
                863,
                2156,
                4312,
                8623
            ]
        }),
        new DivinityOfferingCostBase(4, <DivinityOfferingCostModel>{
            "divinesPleased": 4,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                427,
                2133,
                4266,
                10665,
                21330,
                42659
            ]
        }),
        new DivinityOfferingCostBase(5, <DivinityOfferingCostModel>{
            "divinesPleased": 5,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1952,
                9758,
                19516,
                48789,
                97577,
                195154
            ]
        }),
        new DivinityOfferingCostBase(6, <DivinityOfferingCostModel>{
            "divinesPleased": 6,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                8431,
                42152,
                84303,
                210756,
                421512,
                843024
            ]
        }),
        new DivinityOfferingCostBase(7, <DivinityOfferingCostModel>{
            "divinesPleased": 7,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                34878,
                174389,
                348778,
                871945,
                1743888.6056119993,
                3487777.2112239986
            ]
        }),
        new DivinityOfferingCostBase(8, <DivinityOfferingCostModel>{
            "divinesPleased": 8,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                139542,
                697710,
                1395418.571489889,
                3488546.428724722,
                6977092.857449444,
                13954185.714898888
            ]
        }),
        new DivinityOfferingCostBase(9, <DivinityOfferingCostModel>{
            "divinesPleased": 9,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                543577,
                2717884.815179732,
                5435769.630359464,
                13589424.07589866,
                27178848.15179732,
                54357696.30359464
            ]
        }),
        new DivinityOfferingCostBase(10, <DivinityOfferingCostModel>{
            "divinesPleased": 10,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                2071874.1189627552,
                10359370.594813777,
                20718741.189627554,
                51796852.97406888,
                103593705.94813776,
                207187411.89627552
            ]
        }),
        new DivinityOfferingCostBase(11, <DivinityOfferingCostModel>{
            "divinesPleased": 11,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                7755579.540835481,
                38777897.70417741,
                77555795.40835482,
                193889488.52088702,
                387778977.04177403,
                775557954.0835481
            ]
        }),
        new DivinityOfferingCostBase(12, <DivinityOfferingCostModel>{
            "divinesPleased": 12,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                28591804.139573246,
                142959020.69786623,
                285918041.39573246,
                714795103.4893311,
                1429590206.9786623,
                2859180413.9573245
            ]
        }),
        new DivinityOfferingCostBase(13, <DivinityOfferingCostModel>{
            "divinesPleased": 13,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                104041409.3184591,
                520207046.5922956,
                1040414093.1845912,
                2601035232.9614778,
                5202070465.9229555,
                10404140931.845911
            ]
        }),
        new DivinityOfferingCostBase(14, <DivinityOfferingCostModel>{
            "divinesPleased": 14,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                374346938.4524662,
                1871734692.262331,
                3743469384.524662,
                9358673461.311655,
                18717346922.62331,
                37434693845.24662
            ]
        }),
        new DivinityOfferingCostBase(15, <DivinityOfferingCostModel>{
            "divinesPleased": 15,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1333724648.5895784,
                6668623242.947892,
                13337246485.895784,
                33343116214.739456,
                66686232429.47891,
                133372464858.95782
            ]
        }),
        new DivinityOfferingCostBase(16, <DivinityOfferingCostModel>{
            "divinesPleased": 16,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                4710764913.014657,
                23553824565.073288,
                47107649130.146576,
                117769122825.36642,
                235538245650.73285,
                471076491301.4657
            ]
        }),
        new DivinityOfferingCostBase(17, <DivinityOfferingCostModel>{
            "divinesPleased": 17,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                16511008981.702333,
                82555044908.51167,
                165110089817.02335,
                412775224542.55835,
                825550449085.1167,
                1651100898170.2334
            ]
        }),
        new DivinityOfferingCostBase(18, <DivinityOfferingCostModel>{
            "divinesPleased": 18,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                57473630693.69856,
                287368153468.49286,
                574736306936.9857,
                1436840767342.464,
                2873681534684.928,
                5747363069369.856
            ]
        }),
        new DivinityOfferingCostBase(19, <DivinityOfferingCostModel>{
            "divinesPleased": 19,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                198828403532.9733,
                994142017664.8665,
                1988284035329.733,
                4970710088324.332,
                9941420176648.664,
                19882840353297.33
            ]
        }),
        new DivinityOfferingCostBase(20, <DivinityOfferingCostModel>{
            "divinesPleased": 20,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                684008253935.2546,
                3420041269676.273,
                6840082539352.546,
                17100206348381.365,
                34200412696762.73,
                68400825393525.46
            ]
        }),
        new DivinityOfferingCostBase(21, <DivinityOfferingCostModel>{
            "divinesPleased": 21,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                2341208843385.2686,
                11706044216926.344,
                23412088433852.688,
                58530221084631.72,
                117060442169263.44,
                234120884338526.88
            ]
        }),
        new DivinityOfferingCostBase(22, <DivinityOfferingCostModel>{
            "divinesPleased": 22,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                7976425361800.94,
                39882126809004.7,
                79764253618009.4,
                199410634045023.5,
                398821268090047,
                797642536180094
            ]
        }),
        new DivinityOfferingCostBase(23, <DivinityOfferingCostModel>{
            "divinesPleased": 23,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                27060438704100.36,
                135302193520501.83,
                270604387041003.66,
                676510967602509,
                1353021935205018,
                2706043870410036
            ]
        }),
        new DivinityOfferingCostBase(24, <DivinityOfferingCostModel>{
            "divinesPleased": 24,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                91446759198131.48,
                457233795990657.5,
                914467591981315,
                2286168979953287,
                4572337959906574,
                9144675919813148.0
            ]
        }),
        new DivinityOfferingCostBase(25, <DivinityOfferingCostModel>{
            "divinesPleased": 25,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                307921531654404.8,
                1539607658272024,
                3079215316544048,
                7698038291360120,
                1.539607658272024e+16,
                3.079215316544048e+16
            ]
        }),
        new DivinityOfferingCostBase(26, <DivinityOfferingCostModel>{
            "divinesPleased": 26,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1033395679575861.2,
                5166978397879307,
                1.0333956795758614e+16,
                2.5834891989396532e+16,
                5.1669783978793064e+16,
                1.0333956795758613e+17
            ]
        }),
        new DivinityOfferingCostBase(27, <DivinityOfferingCostModel>{
            "divinesPleased": 27,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                3457419455564390,
                1.728709727782195e+16,
                3.45741945556439e+16,
                8.643548638910974e+16,
                1.728709727782195e+17,
                3.45741945556439e+17
            ]
        }),
        new DivinityOfferingCostBase(28, <DivinityOfferingCostModel>{
            "divinesPleased": 28,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.153425405836795e+16,
                5.767127029183975e+16,
                1.153425405836795e+17,
                2.883563514591988e+17,
                5.767127029183976e+17,
                1.1534254058367951e+18
            ]
        }),
        new DivinityOfferingCostBase(29, <DivinityOfferingCostModel>{
            "divinesPleased": 29,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                3.837626888535696e+16,
                1.9188134442678483e+17,
                3.8376268885356966e+17,
                9.59406722133924e+17,
                1.918813444267848e+18,
                3.837626888535696e+18
            ]
        }),
        new DivinityOfferingCostBase(30, <DivinityOfferingCostModel>{
            "divinesPleased": 30,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.2736420692786397e+17,
                6.368210346393199e+17,
                1.2736420692786399e+18,
                3.1841051731965993e+18,
                6.368210346393199e+18,
                1.2736420692786397e+19
            ]
        }),
        new DivinityOfferingCostBase(31, <DivinityOfferingCostModel>{
            "divinesPleased": 31,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                4.217080944978905e+17,
                2.1085404724894525e+18,
                4.217080944978905e+18,
                1.0542702362447262e+19,
                2.1085404724894523e+19,
                4.217080944978905e+19
            ]
        }),
        new DivinityOfferingCostBase(32, <DivinityOfferingCostModel>{
            "divinesPleased": 32,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.393216436408962e+18,
                6.96608218204481e+18,
                1.393216436408962e+19,
                3.483041091022405e+19,
                6.96608218204481e+19,
                1.393216436408962e+20
            ]
        }),
        new DivinityOfferingCostBase(33, <DivinityOfferingCostModel>{
            "divinesPleased": 33,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                4.5932918953586565e+18,
                2.2966459476793287e+19,
                4.593291895358657e+19,
                1.1483229738396641e+20,
                2.2966459476793282e+20,
                4.5932918953586563e+20
            ]
        }),
        new DivinityOfferingCostBase(34, <DivinityOfferingCostModel>{
            "divinesPleased": 34,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.5114024007078955e+19,
                7.557012003539478e+19,
                1.5114024007078956e+20,
                3.7785060017697384e+20,
                7.557012003539477e+20,
                1.5114024007078954e+21
            ]
        }),
        new DivinityOfferingCostBase(35, <DivinityOfferingCostModel>{
            "divinesPleased": 35,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                4.9640281931627676e+19,
                2.4820140965813843e+20,
                4.9640281931627685e+20,
                1.241007048290692e+21,
                2.482014096581384e+21,
                4.964028193162768e+21
            ]
        }),
        new DivinityOfferingCostBase(36, <DivinityOfferingCostModel>{
            "divinesPleased": 36,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.627533855792402e+20,
                8.13766927896201e+20,
                1.627533855792402e+21,
                4.068834639481005e+21,
                8.13766927896201e+21,
                1.627533855792402e+22
            ]
        }),
        new DivinityOfferingCostBase(37, <DivinityOfferingCostModel>{
            "divinesPleased": 37,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                5.327305651784571e+20,
                2.6636528258922856e+21,
                5.327305651784571e+21,
                1.3318264129461428e+22,
                2.6636528258922857e+22,
                5.327305651784571e+22
            ]
        }),
        new DivinityOfferingCostBase(38, <DivinityOfferingCostModel>{
            "divinesPleased": 38,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.741021030577983e+21,
                8.705105152889917e+21,
                1.7410210305779834e+22,
                4.352552576444958e+22,
                8.705105152889915e+22,
                1.741021030577983e+23
            ]
        }),
        new DivinityOfferingCostBase(39, <DivinityOfferingCostModel>{
            "divinesPleased": 39,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                5.68137523618382e+21,
                2.8406876180919104e+22,
                5.681375236183821e+22,
                1.420343809045955e+23,
                2.84068761809191e+23,
                5.68137523618382e+23
            ]
        }),
        new DivinityOfferingCostBase(40, <DivinityOfferingCostModel>{
            "divinesPleased": 40,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.8513464733689316e+22,
                9.256732366844659e+22,
                1.8513464733689318e+23,
                4.628366183422329e+23,
                9.256732366844658e+23,
                1.8513464733689315e+24
            ]
        }),
        new DivinityOfferingCostBase(41, <DivinityOfferingCostModel>{
            "divinesPleased": 41,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                6.024709983981465e+22,
                3.0123549919907325e+23,
                6.024709983981465e+23,
                1.5061774959953662e+24,
                3.0123549919907323e+24,
                6.024709983981465e+24
            ]
        }),
        new DivinityOfferingCostBase(42, <DivinityOfferingCostModel>{
            "divinesPleased": 42,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                1.9580608267274304e+23,
                9.790304133637153e+23,
                1.9580608267274306e+24,
                4.895152066818576e+24,
                9.790304133637152e+24,
                1.9580608267274303e+25
            ]
        }),
        new DivinityOfferingCostBase(43, <DivinityOfferingCostModel>{
            "divinesPleased": 43,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                6.355991447240164e+23,
                3.1779957236200815e+24,
                6.355991447240163e+24,
                1.5889978618100409e+25,
                3.1779957236200817e+25,
                6.3559914472401634e+25
            ]
        }),
        new DivinityOfferingCostBase(44, <DivinityOfferingCostModel>{
            "divinesPleased": 44,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                2.0607785010725262e+24,
                1.0303892505362632e+25,
                2.0607785010725265e+25,
                5.151946252681316e+25,
                1.0303892505362631e+26,
                2.0607785010725263e+26
            ]
        }),
        new DivinityOfferingCostBase(45, <DivinityOfferingCostModel>{
            "divinesPleased": 45,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                6.674095952760846e+24,
                3.3370479763804233e+25,
                6.674095952760847e+25,
                1.6685239881902114e+26,
                3.337047976380423e+26,
                6.674095952760845e+26
            ]
        }),
        new DivinityOfferingCostBase(46, <DivinityOfferingCostModel>{
            "divinesPleased": 46,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                2.159173329139102e+25,
                1.0795866645695508e+26,
                2.1591733291391016e+26,
                5.3979333228477545e+26,
                1.0795866645695509e+27,
                2.1591733291391018e+27
            ]
        }),
        new DivinityOfferingCostBase(47, <DivinityOfferingCostModel>{
            "divinesPleased": 47,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                6.97808090716963e+25,
                3.489040453584815e+26,
                6.97808090716963e+26,
                1.7445202267924072e+27,
                3.4890404535848144e+27,
                6.978080907169629e+27
            ]
        }),
        new DivinityOfferingCostBase(48, <DivinityOfferingCostModel>{
            "divinesPleased": 48,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                2.252974263549539e+26,
                1.1264871317747696e+27,
                2.2529742635495392e+27,
                5.632435658873848e+27,
                1.1264871317747696e+28,
                2.2529742635495392e+28
            ]
        }),
        new DivinityOfferingCostBase(49, <DivinityOfferingCostModel>{
            "divinesPleased": 49,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                7.267171317733207e+26,
                3.633585658866604e+27,
                7.267171317733208e+27,
                1.816792829433302e+28,
                3.633585658866604e+28,
                7.267171317733208e+28
            ]
        }),
        new DivinityOfferingCostBase(50, <DivinityOfferingCostModel>{
            "divinesPleased": 50,
            "odds": [
                0.01,
                0.05,
                0.1,
                0.25,
                0.5,
                1
            ],
            "costs": [
                2.3419611643162172e+27,
                1.1709805821581085e+28,
                2.341961164316217e+28,
                5.854902910790543e+28,
                1.1709805821581086e+29,
                2.3419611643162172e+29
            ]
        })    
]
}
