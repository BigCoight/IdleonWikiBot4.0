import { StatBonusGrantModel } from './statBonusGrantModel';
import { StatBonusPlaceModel } from './statBonusPlaceModel';
import { StatBonusTargetModel } from './statBonusTargetModel';
import { StatBonusTermModel } from './statBonusTermModel';

export interface StatBonusModel {
    id: string,
    name?: string,
    grants?: StatBonusGrantModel[],
    includes?: string[],
    unresolved?: StatBonusTermModel[],
    places?: StatBonusPlaceModel[],
    targets?: StatBonusTargetModel[]
}
