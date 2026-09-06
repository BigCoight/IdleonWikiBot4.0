import { UseKindEnum } from '../enum/useKindEnum';

export interface UseModel {
    kind: UseKindEnum,
    repository: string,
    key: string,
    quantity?: number
}
