export interface BehaviourSettingModel {
    id: number,
    fullName: string,
    name: string,
    type?: string,
    order?: number,
    hidden?: boolean,
    description?: string,
    dropdown?: string
}
