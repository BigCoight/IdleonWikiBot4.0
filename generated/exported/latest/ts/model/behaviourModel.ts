import { BehaviourBlockModel } from './behaviourBlockModel';
import { BehaviourEventModel } from './behaviourEventModel';
import { BehaviourSettingModel } from './behaviourSettingModel';

export interface BehaviourModel {
    id: number,
    name: string,
    classname?: string,
    package?: string,
    type?: string,
    actorId?: number,
    sceneId?: number,
    description?: string,
    drawOrder?: number,
    settings?: Record<string, BehaviourSettingModel>,
    events?: BehaviourEventModel[],
    blocks?: BehaviourBlockModel[]
}
