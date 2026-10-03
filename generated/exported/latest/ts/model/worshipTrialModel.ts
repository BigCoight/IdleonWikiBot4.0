import { WorshipTotemModel } from './worshipTotemModel';
import { WorshipWaveModel } from './worshipWaveModel';

export interface WorshipTrialModel {
    index: number,
    name?: string,
    totem: WorshipTotemModel,
    waves: WorshipWaveModel[],
    pathNodes: number[],
    pathNodeFlags: number[]
}
