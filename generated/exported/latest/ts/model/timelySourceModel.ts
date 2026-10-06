import { SourceKindEnum } from '../enum/sourceKindEnum';

export interface TimelySourceModel {
    item: string,
    kind: SourceKindEnum,
    reference?: string,
    name?: string,
    when?: string[],
    chance?: number,
    quantity?: number,
    available: boolean,
    runtime?: boolean
}
