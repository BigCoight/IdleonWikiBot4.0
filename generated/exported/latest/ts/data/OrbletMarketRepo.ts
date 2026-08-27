import { OrbletMarketUpgradeModel } from '../model/orbletMarketUpgradeModel';

export class OrbletMarketUpgradeBase { constructor(public index: number, public data: OrbletMarketUpgradeModel) { } }



export const initOrbletMarketRepo = () => {
    return [    
        new OrbletMarketUpgradeBase(0, <OrbletMarketUpgradeModel>{
            "name": "EMULSION",
            "x1": 2,
            "x2": 50,
            "x3": 5,
            "x4": 1,
            "x5": 1,
            "description": "{% chance to get 1M statues worth of Statue EXP when a Zenith Cluster is formed!"
        }),
        new OrbletMarketUpgradeBase(1, <OrbletMarketUpgradeModel>{
            "name": "HYDRATION",
            "x1": 3,
            "x2": 1.08,
            "x3": 200,
            "x4": 5,
            "x5": 1,
            "description": "+{% Resource Collection for all Outposts"
        }),
        new OrbletMarketUpgradeBase(2, <OrbletMarketUpgradeModel>{
            "name": "TALENTED",
            "x1": 5,
            "x2": 1.12,
            "x3": 100,
            "x4": 1,
            "x5": 1,
            "description": "+{ Talent Points for Royal Guardians"
        }),
        new OrbletMarketUpgradeBase(3, <OrbletMarketUpgradeModel>{
            "name": "FULL CLEAR",
            "x1": 10,
            "x2": 1.25,
            "x3": 50,
            "x4": 1,
            "x5": 4,
            "description": "+{% extra kills for Clearing Mobs in order to build new outposts!"
        }),
        new OrbletMarketUpgradeBase(4, <OrbletMarketUpgradeModel>{
            "name": "GLORIFICATION",
            "x1": 25,
            "x2": 1.25,
            "x3": 50,
            "x4": 4,
            "x5": 1,
            "description": "$"
        }),
        new OrbletMarketUpgradeBase(5, <OrbletMarketUpgradeModel>{
            "name": "INTERVENE",
            "x1": 20,
            "x2": 1.125,
            "x3": 100,
            "x4": 1,
            "x5": 1,
            "description": "}x higher chance for Regal Intervention to trigger!"
        }),
        new OrbletMarketUpgradeBase(6, <OrbletMarketUpgradeModel>{
            "name": "STRONK RANK",
            "x1": 50,
            "x2": 1.2,
            "x3": 50,
            "x4": 5,
            "x5": 1,
            "description": "All kingdom units generate Rank EXP +{% faster"
        }),
        new OrbletMarketUpgradeBase(7, <OrbletMarketUpgradeModel>{
            "name": "BARGAIN",
            "x1": 100,
            "x2": 1.5,
            "x3": 25,
            "x4": 10,
            "x5": 1,
            "description": "All Masterclass upgrades cost +{% less than before"
        }),
        new OrbletMarketUpgradeBase(8, <OrbletMarketUpgradeModel>{
            "name": "LONG RANGE",
            "x1": 200,
            "x2": 1.105,
            "x3": 20,
            "x4": 1,
            "x5": 1,
            "description": "All Outposts get +{px longer connection range"
        }),
        new OrbletMarketUpgradeBase(9, <OrbletMarketUpgradeModel>{
            "name": "PARCHMORE",
            "x1": 500,
            "x2": 1.15,
            "x3": 100,
            "x4": 1,
            "x5": 1,
            "description": "+{% Parchment of Enchantment Drop Rate from Verminous Rats"
        })    
]
}
