import { LabRingModel } from './labRingModel';

export interface LabBoardModel {
    nodeRanges?: Record<string, number>,
    jewelRanges?: Record<string, number>,
    baseRange: number,
    ring: LabRingModel,
    nodeFrame: number,
    nodeInset: number,
    jewelOffset: number,
    backgroundY: number,
    prismY: number
}
