import axios from 'axios'

/**
 * The only HTTP client in the app. Always import this one instead of plain
 * axios, so the backend address is configured in a single place.
 */
export const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_URL ?? 'http://localhost:8000',
  timeout: 10_000,
})

/** Turns any error from an API function into a message we can show to the user. */
export function getErrorMessage(error: unknown): string {
  if (axios.isAxiosError(error)) {
    if (!error.response) return 'Brak połączenia z serwerem.'
    // FastAPI: raise HTTPException(status_code=409, detail="...")
    const detail: unknown = error.response.data?.detail
    return typeof detail === 'string' ? detail : 'Serwer odrzucił żądanie.'
  }
  return error instanceof Error ? error.message : 'Wystąpił nieznany błąd.'
}
