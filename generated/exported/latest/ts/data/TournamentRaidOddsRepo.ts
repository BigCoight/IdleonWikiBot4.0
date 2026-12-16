import { TournamentRaidOddsModel } from '../model/tournamentRaidOddsModel';

export class TournamentRaidOddsBase { constructor(public index: number, public data: TournamentRaidOddsModel) { } }



export const initTournamentRaidOddsRepo = () => {
    return [    
        new TournamentRaidOddsBase(0, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 1000,
            "chances": [
                0.03174596325453821,
                0.013481966959855861,
                0.008229465227314183,
                0.0047443292723676,
                0.003322795538771073,
                0.0027046019242178837,
                0.0021518720120633325
            ]
        }),
        new TournamentRaidOddsBase(1, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 2000,
            "chances": [
                0.5397185594859426,
                0.573173366986881,
                0.590152882585557,
                0.6080535590513569,
                0.6192673272568103,
                0.6256667244972263,
                0.6327265329612936
            ]
        }),
        new TournamentRaidOddsBase(2, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 3000,
            "chances": [
                0.8746940288367059,
                0.9386956015320436,
                0.9618656042505789,
                0.9792169413852657,
                0.9867278616437692,
                0.9900076742698105,
                0.99288711154367
            ]
        }),
        new TournamentRaidOddsBase(3, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 5000,
            "chances": [
                0.9908487572333493,
                0.9992382164753241,
                0.9998793263254815,
                0.99999100730063,
                0.9999989129817064,
                0.9999997408394135,
                0.9999999582961457
            ]
        }),
        new TournamentRaidOddsBase(4, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 7500,
            "chances": [
                0.9993889089312462,
                0.9999939700170155,
                0.9999998397462555,
                0.9999999992942742,
                0.9999999999936675,
                0.9999999999997822,
                1.0000000000000016
            ]
        }),
        new TournamentRaidOddsBase(5, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 10000,
            "chances": [
                0.9999306286524011,
                0.9999998913631737,
                0.9999999994246104,
                0.9999999999998291,
                1,
                0.9999999999999999,
                1.0000000000000002
            ]
        }),
        new TournamentRaidOddsBase(6, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 15000,
            "chances": [
                0.9999975295317998,
                0.9999999998000966,
                0.9999999999999281,
                1.0000000000000002,
                1,
                1.0000000000000002,
                0.9999999999999999
            ]
        }),
        new TournamentRaidOddsBase(7, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 20000,
            "chances": [
                0.9999997992141216,
                0.9999999999983846,
                0.9999999999999999,
                1,
                1,
                1,
                1.0000000000000002
            ]
        }),
        new TournamentRaidOddsBase(8, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 30000,
            "chances": [
                0.9999999949504006,
                0.999999999999999,
                0.9999999999999997,
                1,
                1,
                1.0000000000000002,
                1
            ]
        }),
        new TournamentRaidOddsBase(9, <TournamentRaidOddsModel>{
            "difficulty": "Beginner Raid",
            "raid": "Bubble Beach",
            "power": 50000,
            "chances": [
                0.9999999999587478,
                0.9999999999999996,
                1,
                0.9999999999999997,
                1,
                1,
                1
            ]
        }),
        new TournamentRaidOddsBase(10, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 1000,
            "chances": [
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(11, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 2000,
            "chances": [
                5.506234073969409e-05,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(12, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 3000,
            "chances": [
                0.007045250667719629,
                0.0011021643169608992,
                0.0003208074766590386,
                6.72562781244216e-05,
                2.1524135830671908e-05,
                1.0538139120747908e-05,
                4.51181967081802e-06
            ]
        }),
        new TournamentRaidOddsBase(13, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 5000,
            "chances": [
                0.2065444942670587,
                0.15837336239243824,
                0.13209876076788138,
                0.10435528712351212,
                0.08743603245187953,
                0.07807258737853252,
                0.06806905407154061
            ]
        }),
        new TournamentRaidOddsBase(14, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 7500,
            "chances": [
                0.640503845611581,
                0.7052516222046681,
                0.7409743617995734,
                0.780812542244523,
                0.806886663162452,
                0.8221232265728733,
                0.8391952610284236
            ]
        }),
        new TournamentRaidOddsBase(15, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 10000,
            "chances": [
                0.8711353813729926,
                0.9421591704512969,
                0.9678300825851439,
                0.9859462086974009,
                0.9928594693359296,
                0.995494898501604,
                0.9974944704164994
            ]
        }),
        new TournamentRaidOddsBase(16, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 15000,
            "chances": [
                0.9835979236208494,
                0.9983642476112019,
                0.9997362021528567,
                0.9999830920516204,
                0.9999984366024057,
                0.9999997086595097,
                0.9999999676814948
            ]
        }),
        new TournamentRaidOddsBase(17, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 20000,
            "chances": [
                0.9973625679900324,
                0.9999405198763237,
                0.9999973444500998,
                0.9999999789494157,
                0.9999999997218773,
                0.9999999999876658,
                0.9999999999998032
            ]
        }),
        new TournamentRaidOddsBase(18, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 30000,
            "chances": [
                0.9998647642972848,
                0.9999997685677127,
                0.999999998975017,
                0.999999999999839,
                1,
                1.0000000000000004,
                1.0000000000000002
            ]
        }),
        new TournamentRaidOddsBase(19, <TournamentRaidOddsModel>{
            "difficulty": "Veteran Raid",
            "raid": "Colder Depths",
            "power": 50000,
            "chances": [
                0.9999980037793039,
                0.9999999999279778,
                0.9999999999999909,
                0.9999999999999994,
                0.9999999999999999,
                1.0000000000000002,
                0.9999999999999999
            ]
        }),
        new TournamentRaidOddsBase(20, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 1000,
            "chances": [
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(21, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 2000,
            "chances": [
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(22, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 3000,
            "chances": [
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(23, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 5000,
            "chances": [
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(24, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 7500,
            "chances": [
                0.0007994013802862603,
                2.0697192687490155e-05,
                1.293776948178527e-06,
                undefined,
                undefined,
                undefined,
                undefined
            ]
        }),
        new TournamentRaidOddsBase(25, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 10000,
            "chances": [
                0.017991022811051555,
                0.003178278223782387,
                0.0008340332841314714,
                0.00011629760214245299,
                2.1564444594050298e-05,
                6.5606133954364125e-06,
                1.3566095424367024e-06
            ]
        }),
        new TournamentRaidOddsBase(26, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 15000,
            "chances": [
                0.23116261335913887,
                0.17789794354036642,
                0.14551381932564628,
                0.1082646643541081,
                0.08391264620857423,
                0.06995734012533228,
                0.05479753690193716
            ]
        }),
        new TournamentRaidOddsBase(27, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 20000,
            "chances": [
                0.5573630959415443,
                0.6044946841465509,
                0.6329304724411073,
                0.6684758340048675,
                0.695120563552175,
                0.7124607212312543,
                0.7339483832531419
            ]
        }),
        new TournamentRaidOddsBase(28, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 30000,
            "chances": [
                0.898310058650108,
                0.9649966961982717,
                0.9853103524628822,
                0.9963148963721868,
                0.9989931614929487,
                0.9996234577447474,
                0.9999055840459448
            ]
        }),
        new TournamentRaidOddsBase(29, <TournamentRaidOddsModel>{
            "difficulty": "Nightmare Raid",
            "raid": "The Watery Grave",
            "power": 50000,
            "chances": [
                0.9942836925510895,
                0.9998153868319812,
                0.9999907993543218,
                0.9999999413319312,
                0.9999999995775635,
                0.9999999999897863,
                0.9999999999999262
            ]
        })    
]
}
