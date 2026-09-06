import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface TalentDetailModel {
    id: number,
    name: string,
    description?: GameText,
    bonus?: GameText,
    first?: ScalingModel,
    second?: ScalingModel
}
