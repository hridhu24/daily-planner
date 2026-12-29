
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL

export interface ApiErrorResponse {
  error: {
    code: string
    message: string
    details: unknown[]
  }
}

export class ApiError extends Error {
  status: number
  code: string
  details: unknown[]

  constructor(
    message: string,
    status: number,
    code = 'UNKNOWN_ERROR',
    details: unknown[] = [],
  ) {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.code = code
    this.details = details
  }
}

interface RequestOptions extends Omit<RequestInit, 'body'> {
  body?: unknown
}

async function request<T>(
  endpoint: string,
  options: RequestOptions = {},
): Promise<T> {
  if (!API_BASE_URL) {
    throw new Error('VITE_API_BASE_URL is not configured.')
  }

  const { body, headers, ...fetchOptions } = options

  const requestHeaders = new Headers(headers)

  if (body !== undefined && !(body instanceof FormData)) {
    requestHeaders.set('Content-Type', 'application/json')
  }

  requestHeaders.set('Accept', 'application/json')

  let response: Response

  try {
    response = await fetch(
      `${API_BASE_URL.replace(/\/$/, '')}/${endpoint.replace(/^\//, '')}`,
      {
        ...fetchOptions,
        headers: requestHeaders,
        body:
          body === undefined
            ? undefined
            : body instanceof FormData
              ? body
              : JSON.stringify(body),
      },
    )
  } catch {
    throw new ApiError(
      'Unable to connect to the Daily Planner API.',
      0,
      'NETWORK_ERROR',
    )
  }

  if (!response.ok) {
    let errorData: Partial<ApiErrorResponse> = {}

    try {
      errorData = await response.json()
    } catch {
      // The server did not return a JSON error response.
    }

    throw new ApiError(
      errorData.error?.message ?? 'An unexpected API error occurred.',
      response.status,
      errorData.error?.code ?? 'HTTP_ERROR',
      errorData.error?.details ?? [],
    )
  }

  if (response.status === 204) {
    return undefined as T
  }

  return response.json() as Promise<T>
}

export const apiClient = {
  get<T>(endpoint: string, options?: RequestOptions) {
    return request<T>(endpoint, { ...options, method: 'GET' })
  },

  post<T>(endpoint: string, body?: unknown, options?: RequestOptions) {
    return request<T>(endpoint, { ...options, method: 'POST', body })
  },

  put<T>(endpoint: string, body?: unknown, options?: RequestOptions) {
    return request<T>(endpoint, { ...options, method: 'PUT', body })
  },

  patch<T>(endpoint: string, body?: unknown, options?: RequestOptions) {
    return request<T>(endpoint, { ...options, method: 'PATCH', body })
  },

  delete<T>(endpoint: string, options?: RequestOptions) {
    return request<T>(endpoint, { ...options, method: 'DELETE' })
  },
}
