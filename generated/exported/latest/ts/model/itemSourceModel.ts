import { SourceKindEnum } from '../enum/sourceKindEnum';
import { SourceNamedByEnum } from '../enum/sourceNamedByEnum';

export interface ItemSourceModel {
    kind: SourceKindEnum,
    reference?: string,
    name?: string,
    page?: string,
    quantity?: number,
    chance?: number,
    table?: string,
    rolls?: number,
    origin?: string,
    namedBy?: SourceNamedByEnum,
    runtime?: boolean
}
