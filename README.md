# Verdant 🌿

A plant-care mobile app. You photograph a plant, AI identifies it, and Verdant checks your local weather and builds a care plan. It then tracks watering with reminders and a GitHub-style heatmap.

- **Design:** [`design/design-fresh-mint.png`](design/design-fresh-mint.png). The brief is in [`design/PROMPT.md`](design/PROMPT.md).
- **API contract:** [`docs/api-contract.md`](docs/api-contract.md)

| Part | Stack |
|---|---|
| `apps/mobile` | Expo (SDK 58) + Expo Router + TypeScript + NativeWind, TanStack Query |
| `apps/api` | Python 3.12 + FastAPI + Pydantic AI (pip + venv, Ruff, pytest) |
| Services | PlantNet (identification), Gemini (LLM), Open-Meteo (weather), Supabase (Postgres, auth, photo storage) |
| Deploy | Render (API), EAS (app) |

```
apps/
  mobile/     Expo app — routes in src/app/, components, api client + generated types
  api/        FastAPI — routers, schemas (= contract), services, agent, mocks
supabase/
  migrations/ SQL schema + RLS
docs/         api-contract.md
design/       brief + design reference
```

## Run the API (mock mode)

The API starts in **`MOCK_MODE`**: every endpoint returns fixture data, including a streamed mock identify flow. That lets mobile work go ahead before the backend is built.

```bash
cd apps/api
python3.12 -m venv .venv          # 3.11 works locally too
source .venv/bin/activate
pip install -r requirements-dev.txt -e .
cp .env.example .env              # MOCK_MODE=true by default
fastapi dev src/verdant_api/main.py
```

- Open http://localhost:8000/docs.
- Try the identify stream:
  ```bash
  curl -N -X POST localhost:8000/v1/identify -H 'content-type: application/json' \
    -d '{"photo_path":"x.jpg","environment":"indoor","city":"Tel Aviv"}'
  ```
- Checks: `ruff check . && ruff format --check . && pytest`
- Dependencies: add them to `pyproject.toml`, then re-pin:
  ```bash
  pip-compile --strip-extras -o requirements.txt pyproject.toml
  pip-compile --strip-extras --extra dev -o requirements-dev.txt pyproject.toml
  ```

## Run the mobile app

```bash
cd apps/mobile
npm install
cp .env.example .env.local        # set EXPO_PUBLIC_API_URL (use your LAN IP on a real device)
npx expo start
```

- Checks: `npm run lint && npm run typecheck`
- Some native modules (camera, notifications) need a development build rather than Expo Go: `npx expo run:ios`, or `eas build --profile development`.

## Changing the API contract

1. Edit the Pydantic models in `apps/api/src/verdant_api/schemas/` and the mocks.
2. `cd apps/api && python -m verdant_api.export_openapi` (writes `openapi.json`).
3. `cd apps/mobile && npm run gen:api` (writes `src/api/schema.d.ts`).
4. Update `docs/api-contract.md`. CI fails if the spec or the generated types are out of date.

## Supabase

1. Create a project. Copy the URL, anon key and service-role key into the two `.env` files.
2. Apply the schema: `npx supabase link --project-ref <ref> && npx supabase db push`. This applies `supabase/migrations/` (tables, RLS, profile trigger, `plant-photos` bucket).

## Working together

- Each feature is split into an `api` task and a `mobile` task. Mobile builds against the mock API; the API replaces the mocks router by router, removing `mock_only` from a router once it's real.
- Work on feature branches and open small PRs into `main`. CI runs Ruff and pytest for the API, and lint plus tsc for mobile.
- Never commit secrets: only the `.env.example` files are tracked.
