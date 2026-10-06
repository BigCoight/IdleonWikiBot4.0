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
    condition?: string,
    origin?: string,
    namedBy?: SourceNamedByEnum,
    runtime?: boolean,
    when?: string[],
    available?: boolean
}
