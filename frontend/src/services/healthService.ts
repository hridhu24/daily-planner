
import { apiClient } from './apiClient'

export interface HealthResponse {
  status: string
  app_name: string
}

export interface DatabaseHealthResponse {
  status: string
  database: string
}

export const healthService = {
  checkApi(): Promise<HealthResponse> {
    return apiClient.get<HealthResponse>('/health')
  },

  checkDatabase(): Promise<DatabaseHealthResponse> {
    return apiClient.get<DatabaseHealthResponse>('/health/database')
  },
}
