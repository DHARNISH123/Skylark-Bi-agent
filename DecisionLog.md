# Decision Log

| Decision | Rationale |
|---|---|
| Monday.com is the source of truth | The service retrieves the two configured boards over the GraphQL API, rather than using Excel exports. |
| Short-lived cache (60 seconds) | Reduces API traffic while keeping the chat data near-live. `GET /refresh` bypasses it. |
| Deterministic metrics before AI | Counts, totals, rankings, late work orders and billing signals are calculated in Python so the model formats grounded data rather than inventing calculations. |
| Missing data is disclosed | The prompt and metrics layer identify unavailable numeric fields and empty boards. |
| Secrets are environment-only | `.env` is ignored; `.env.example` documents required variables. |
| Separate deployments | FastAPI is designed for Render and Vite for Vercel, with the frontend backend URL supplied by `VITE_API_BASE_URL`. |
