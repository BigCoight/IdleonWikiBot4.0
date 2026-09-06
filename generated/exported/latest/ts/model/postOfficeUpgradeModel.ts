import { GameText } from './gameText';
import { ScalingModel } from './scalingModel';

export interface PostOfficeUpgradeModel {
    bonus: GameText,
    scaling?: ScalingModel,
    bonusKey: string,
    investmentReq: number
}
