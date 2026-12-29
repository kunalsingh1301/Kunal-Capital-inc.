// How the app talks to our backend, e.g. `await api.get<Thread[]>('/threads')`.
// The user's token is added automatically. Failures throw an ApiError.
import { request } from '@/lib/http'

export const api = {
  get: <T>(path: string, signal?: AbortSignal) => request<T>('GET', path, { signal }),
  post: <T>(path: string, body?: unknown, signal?: AbortSignal) =>
    request<T>('POST', path, { body, signal }),
  put: <T>(path: string, body?: unknown, signal?: AbortSignal) =>
    request<T>('PUT', path, { body, signal }),
  patch: <T>(path: string, body?: unknown, signal?: AbortSignal) =>
    request<T>('PATCH', path, { body, signal }),
  delete: <T = void>(path: string, signal?: AbortSignal) =>
    request<T>('DELETE', path, { signal }),
}
