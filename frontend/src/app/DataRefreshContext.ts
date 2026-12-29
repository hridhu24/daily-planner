import { createContext } from 'react'

export interface DataRefreshContextValue {
  refreshKey: number
  triggerRefresh: () => void
}

export const DataRefreshContext =
  createContext<DataRefreshContextValue | undefined>(undefined)