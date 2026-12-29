// Sends requests to our backend: adds the user's token, handles JSON and timeouts,
// and turns every failure into an ApiError. Use it through `api` in api.ts.
import { env } from '@/lib/env'
import { getAccessToken } from '@/lib/supabase'

const TIMEOUT_MS = 30_000

export class ApiError extends Error {
  /** The HTTP status, or null if no response arrived. */
  readonly status: number | null

  constructor(message: string, status: number | null, options?: ErrorOptions) {
    super(message, options)
    this.name = 'ApiError'
    this.status = status
  }

  /** True when no response arrived: backend down, CORS blocked, offline or timed out. */
  get isNetworkError(): boolean {
    return this.status === null
  }
}

export interface RequestOptions {
  body?: unknown
  /** Lets the caller cancel, e.g. when the user leaves the page. */
  signal?: AbortSignal
}

export async function request<T>(
  method: string,
  path: string,
  { body, signal }: RequestOptions = {},
): Promise<T> {
  const headers = new Headers({ Accept: 'application/json' })
  const token = await getAccessToken()
  if (token) headers.set('Authorization', `Bearer ${token}`)
  if (body !== undefined) headers.set('Content-Type', 'application/json')

  const timeout = AbortSignal.timeout(TIMEOUT_MS)
  let response: Response
  let text: string
  try {
    response = await fetch(`${env.apiBaseUrl}${path}`, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
      signal: signal ? AbortSignal.any([signal, timeout]) : timeout,
    })
    text = await response.text()
  } catch (error) {
    // The caller cancelled on purpose, so this isn't a failure to report.
    if (signal?.aborted) throw error
    const message = timeout.aborted ? 'The server took too long to respond' : 'Could not reach the server'
    throw new ApiError(message, null, { cause: error })
  }

  if (!response.ok) throw new ApiError(errorMessage(response.status, text), response.status)
  // Some successful responses have no body, e.g. 204 after a delete.
  return (text ? JSON.parse(text) : undefined) as T
}

/** FastAPI sends errors as {"detail": "..."}. Anything else gets a generic message. */
function errorMessage(status: number, text: string): string {
  try {
    const { detail } = JSON.parse(text) as { detail?: unknown }
    if (typeof detail === 'string') return detail
  } catch {
    // Not JSON, e.g. an HTML error page from a proxy.
  }
  return `Request failed (${status})`
}
