import { FrameBobModel } from './frameBobModel';
import { FrameRuleModel } from './frameRuleModel';
import { FrameSquashModel } from './frameSquashModel';

export interface FrameRulesModel {
    rules: FrameRuleModel[],
    bobs: FrameBobModel[],
    squashes: FrameSquashModel[]
}
