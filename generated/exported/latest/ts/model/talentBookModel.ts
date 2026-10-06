import { SourceKindEnum } from '../enum/sourceKindEnum';
import { SourceNamedByEnum } from '../enum/sourceNamedByEnum';

export interface TalentBookModel {
    kind: SourceKindEnum,
    reference?: string,
    name?: string,
    namedBy?: SourceNamedByEnum,
    low?: number,
    high?: number,
    chance?: number,
    table?: string,
    cost?: number,
    giver?: string,
    origin?: string
}
