import { EventBoxCapRewardModel } from './eventBoxCapRewardModel';
import { EventBoxLevelStepModel } from './eventBoxLevelStepModel';
import { EventBoxSlotCapModel } from './eventBoxSlotCapModel';
import { EventTokenModel } from './eventTokenModel';

export interface EventBoxDropModel {
    key?: string,
    item?: string,
    itemFrom?: string,
    place: string,
    gates?: string[],
    oneIn: string,
    oneInAtLeast?: number,
    oneInBase?: number,
    oneInSteps?: EventBoxLevelStepModel[],
    oneInLevelCap?: number,
    levelAbove?: number,
    caps?: EventBoxSlotCapModel[],
    onDrop?: Record<string, number>,
    atCap?: EventBoxCapRewardModel,
    tokens?: EventTokenModel[],
    tokensFromLevel?: number
}
