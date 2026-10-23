export interface StatBonusGrantModel {
    repository: string,
    key: string,
    name: string,
    slot?: number,
    term: string,
    text?: string,
    percent?: boolean,
    via?: string,
    viaArgument?: string,
    where?: string,
    target?: string,
    stacks?: string[],
    group?: string,
    divides?: boolean,
    equipment?: string,
    into?: string,
    intoName?: string
}
