/**
 * Base URL for backend API requests.
 * Uses NEXT_PUBLIC_API_URL when configured, defaults to the local FastAPI
 * server during Next.js development, and falls back to same-origin relative
 * paths for production static exports served by FastAPI.
 */
export const API =
  process.env.NEXT_PUBLIC_API_URL ||
  (process.env.NODE_ENV === "development" ? "http://localhost:8000" : "");
