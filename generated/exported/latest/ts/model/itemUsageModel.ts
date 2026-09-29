import { UseKindEnum } from '../enum/useKindEnum';

export interface ItemUsageModel {
    kind: UseKindEnum,
    repository: string,
    key: string,
    quantity?: number
}
