import { GameText } from '../model/gameText';
import { OrbletOfferModel } from '../model/orbletOfferModel';

export class OrbletOfferBase { constructor(public index: number, public data: OrbletOfferModel) { } }



export const initOrbletOfferRepo = () => {
    return [    
        new OrbletOfferBase(0, <OrbletOfferModel>{
            "index": 0,
            "position": 1,
            "name": new GameText("EMULSION"),
            "kind": "upgrade",
            "description": new GameText("{%_chance_to_get_1M_statues_worth_of_Statue_EXP_when_a_Zenith_Cluster_is_formed!"),
            "bonusPerLevel": 1,
            "maxLevel": 5,
            "levels": 5,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(1, <OrbletOfferModel>{
            "index": 1,
            "position": 2,
            "name": new GameText("HYDRATION"),
            "kind": "upgrade",
            "description": new GameText("+{%_Resource_Collection_for_all_Outposts"),
            "bonusPerLevel": 5,
            "maxLevel": 200,
            "levels": 200,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(2, <OrbletOfferModel>{
            "index": 2,
            "position": 3,
            "name": new GameText("TALENTED"),
            "kind": "upgrade",
            "description": new GameText("+{_Talent_Points_for_Royal_Guardians"),
            "bonusPerLevel": 1,
            "maxLevel": 100,
            "levels": 100,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(3, <OrbletOfferModel>{
            "index": 3,
            "position": 4,
            "name": new GameText("FULL_CLEAR"),
            "kind": "upgrade",
            "description": new GameText("+{%_extra_kills_for_Clearing_Mobs_in_order_to_build_new_outposts!"),
            "bonusPerLevel": 1,
            "maxLevel": 50,
            "levels": 50,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(4, <OrbletOfferModel>{
            "index": 4,
            "position": 5,
            "name": new GameText("GLORIFICATION"),
            "kind": "glory",
            "description": new GameText("$"),
            "bonusPerLevel": 4,
            "maxLevel": undefined,
            "levels": 50,
            "price": 32,
            "shownPrice": 25,
            "offer": "10% chance to Glorify the current Outpost",
            "glorified": "This outpost is Glorified! It gets +10 PTS, 2x Rank EXP, and +1 Worker.",
            "noOutpost": "This map has no outpost."
        }),
        new OrbletOfferBase(5, <OrbletOfferModel>{
            "index": 5,
            "position": 6,
            "name": new GameText("INTERVENE"),
            "kind": "upgrade",
            "description": new GameText("}x_higher_chance_for_Regal_Intervention_to_trigger!"),
            "bonusPerLevel": 1,
            "maxLevel": 100,
            "levels": 100,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(6, <OrbletOfferModel>{
            "index": 6,
            "position": 7,
            "name": new GameText("STRONK_RANK"),
            "kind": "upgrade",
            "description": new GameText("All_kingdom_units_generate_Rank_EXP_+{%_faster"),
            "bonusPerLevel": 5,
            "maxLevel": 50,
            "levels": 50,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(7, <OrbletOfferModel>{
            "index": 7,
            "position": 8,
            "name": new GameText("BARGAIN"),
            "kind": "upgrade",
            "description": new GameText("All_Masterclass_upgrades_cost_+{%_less_than_before"),
            "bonusPerLevel": 10,
            "maxLevel": 25,
            "levels": 25,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(8, <OrbletOfferModel>{
            "index": 8,
            "position": 9,
            "name": new GameText("LONG_RANGE"),
            "kind": "upgrade",
            "description": new GameText("All_Outposts_get_+{px_longer_connection_range"),
            "bonusPerLevel": 1,
            "maxLevel": 20,
            "levels": 20,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        }),
        new OrbletOfferBase(9, <OrbletOfferModel>{
            "index": 9,
            "position": 10,
            "name": new GameText("PARCHMORE"),
            "kind": "upgrade",
            "description": new GameText("+{%_Parchment_of_Enchantment_Drop_Rate_from_Verminous_Rats"),
            "bonusPerLevel": 1,
            "maxLevel": 100,
            "levels": 100,
            "price": undefined,
            "shownPrice": undefined,
            "offer": undefined,
            "glorified": undefined,
            "noOutpost": undefined
        })    
]
}
