import { PetGambleModel } from './petGambleModel';
import { WishGambleModel } from './wishGambleModel';

export interface EventPetEraModel {
    kind: string,
    first: string,
    last: string,
    published?: string,
    event?: string,
    wish?: WishGambleModel,
    pet?: PetGambleModel,
    companion?: string,
    carries?: boolean
}
