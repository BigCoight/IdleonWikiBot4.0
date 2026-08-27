import { SourceKindEnum } from '../enum/sourceKindEnum';

export interface SourceModel {
    kind: SourceKindEnum,
    reference?: string,
    name?: string,
    page?: string,
    quantity?: number,
    chance?: number
}
