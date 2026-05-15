export interface Asset {
    id: number;
    name: string;
    serial_number: string;
    category: string;
    is_active: boolean;
    value?: number;
}

export interface AssetUpdate {
    name?: string;
    serial_number?: string;
    category?: string;
    is_active?: boolean;
    value?: number;
}