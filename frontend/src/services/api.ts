import axios from 'axios';
import type {Asset, AssetUpdate} from '../types/asset';


const api = axios.create({
        baseURL: 'http://127.0.0.1:8000',
})

export const assetServices = {
    getAll: async (): Promise<Asset[]> => {
        const response = await api.get<Asset[]>('/assets');
        return response.data;
    },

    getById: async (id: number): Promise<Asset> => {
        const response = await api.get<Asset>(`/assets/${id}`);
        return response.data;
    
    },

    create: async (asset: Asset) : Promise<Asset> => {
        const response = await api.post<Asset>('/assets', asset);
        return response.data;
    },

    update: async (id: number, assetData: AssetUpdate): Promise<Asset> => {
        const response = await api.patch<Asset>(`/assets/${id}`, assetData);
        return response.data;
    },

    delete: async (id: number): Promise<void> => {
        await api.delete(`/assets/${id}`);
    }
}