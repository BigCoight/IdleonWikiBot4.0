import { SourceKindEnum } from '../enum/sourceKindEnum';
import { SourceNamedByEnum } from '../enum/sourceNamedByEnum';

export interface SourceModel {
    kind: SourceKindEnum,
    reference?: string,
    name?: string,
    page?: string,
    quantity?: number,
    chance?: number,
    origin?: string,
    namedBy?: SourceNamedByEnum,
    runtime?: boolean
}
