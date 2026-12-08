# Notes
- **Broke:** `min_years` took the last number ("0-2 yrs" → 2), so 0-2 and 1-3 yr fresher posts were dropped. City aliases and dedupe were case-sensitive.
- **Changed:** alias lookup uses `c.lower()`; `min_years` returns `min()`; dedupe key = lowercased company/title + normalized city (so "bangalore"/"Bengaluru" also dedupe).
- **Added:** `search(jobs, city, role_contains, fresher_only)`, newest first; FastAPI `GET /jobs?city=&q=&fresher_only=` (chose FastAPI for typed query params and the free `/docs` page). Original tests untouched; all 3 pass.
- **Threw away:** URL-based dedupe (stripping utm params). The test passes on company+title+city, and two different posts can share a URL host. A nested duplicate folder from unzipping.