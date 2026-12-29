
import { useCallback, useState } from 'react'

interface ApiRequestState<T> {
  data: T | null
  loading: boolean
  error: string | null
}

export function useApiRequest<T>() {
  const [state, setState] = useState<ApiRequestState<T>>({
    data: null,
    loading: false,
    error: null,
  })

  const execute = useCallback(async (request: () => Promise<T>): Promise<T> => {
    setState((previous) => ({
      ...previous,
      loading: true,
      error: null,
    }))

    try {
      const data = await request()

      setState({
        data,
        loading: false,
        error: null,
      })

      return data
    } catch (error) {
      const message =
        error instanceof Error ? error.message : 'An unexpected error occurred.'

      setState((previous) => ({
        ...previous,
        loading: false,
        error: message,
      }))

      throw error
    }
  }, [])

  const reset = useCallback(() => {
    setState({
      data: null,
      loading: false,
      error: null,
    })
  }, [])

  return {
    ...state,
    execute,
    reset,
  }
}
