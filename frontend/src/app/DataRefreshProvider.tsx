import {
  useCallback,
  useMemo,
  useState,
  type ReactNode,
} from 'react'
import { DataRefreshContext } from './DataRefreshContext'

interface DataRefreshProviderProps {
  children: ReactNode
}

export function DataRefreshProvider({
  children,
}: DataRefreshProviderProps) {
  const [refreshKey, setRefreshKey] = useState(0)

  const triggerRefresh = useCallback(() => {
    setRefreshKey((previous) => previous + 1)
  }, [])

  const value = useMemo(
    () => ({ refreshKey, triggerRefresh }),
    [refreshKey, triggerRefresh],
  )

  return (
    <DataRefreshContext.Provider value={value}>
      {children}
    </DataRefreshContext.Provider>
  )
}