# Verdant API contract

The **source of truth** is the Pydantic models in `apps/api/src/verdant_api/schemas/`. The exported spec in `apps/api/openapi.json` comes from those models, and so do the mobile types in `apps/mobile/src/api/schema.d.ts`. This page is the readable summary. **Any contract change must update this file and re-export the spec, in the same PR** (see "Changing the contract").

- Base URL: `EXPO_PUBLIC_API_URL` (local: `http://localhost:8000`). Interactive docs: `/docs`.
- Auth: `Authorization: Bearer <Supabase access token>` on every `/v1` endpoint.
  - `401 unauthorized` if the token is missing or invalid.
  - With `MOCK_MODE=true`, a missing token is allowed and resolves to a demo user.
- Errors always look like this: `{"error": {"code": "not_found", "message": "Plant not found"}}`.
  - Codes: `unauthorized`, `not_found`, `validation_error` (422), `not_implemented` (501, a real implementation is still pending), `http_error`.
- Dates are ISO 8601. `date` = `YYYY-MM-DD`. Timestamps are UTC (`…Z`). `time` = `HH:MM[:SS]`.

## Endpoints

| Method & path | Request | Response |
|---|---|---|
| `GET /health` | – | `{status: "ok"}` |
| `GET /v1/me` | – | `Profile` |
| `PATCH /v1/me` | `ProfileUpdate` (any of `display_name, country, city, lat, lon, timezone`) | `Profile` |
| `GET /v1/dashboard` | – | `Dashboard` |
| `GET /v1/plants?filter=all\|thirsty\|indoor\|outdoor&q=` | – | `PlantList` |
| `POST /v1/plants` | `{scan_id, room?}` (Add to My Plants) **or** manual `PlantCreateManual` | `201 Plant` |
| `GET /v1/plants/{id}` | – | `PlantDetail` |
| `PATCH /v1/plants/{id}` | `PlantUpdate` | `PlantDetail` |
| `DELETE /v1/plants/{id}` | – | `204` (archives the plant) |
| `POST /v1/plants/{id}/waterings` | `{watered_at?}` (defaults to now) | `201 WateringResult` |
| `DELETE /v1/plants/{id}/waterings/{watering_id}` | – (undo) | `204` |
| `GET /v1/plants/{id}/heatmap?weeks=17` | – | `Heatmap` (weeks 1–53) |
| `GET /v1/plants/{id}/reminder` | – | `Reminder` |
| `PUT /v1/plants/{id}/reminder` | `ReminderUpdate` | `Reminder` |
| `POST /v1/photos/upload-url` | `{content_type: "image/jpeg"\|"image/png"\|"image/webp"}` | `UploadUrl` |
| `GET /v1/weather?lat=&lon=` | – | `Weather` |
| `GET /v1/geocode?q=` | – (≥ 2 chars) | `GeocodeResult[]` |
| `POST /v1/identify` | `IdentifyRequest` | `text/event-stream` (see below) |

## Shapes

```ts
WateringStatus = { kind: "overdue" | "due_today" | "upcoming", days: number } // overdue: days late; upcoming: days until due
Accent         = "yellow" | "sky" | "pink" | "lilac" | "green"              // pastel card color
Weather        = { city, temp_c, humidity_pct, rain_7d_mm, summary }
GeocodeResult  = { name, country, lat, lon }
Profile        = { id, display_name?, country?, city?, lat?, lon?, timezone? }

Plant = {
  id, scan_id?, common_name, scientific_name?, plant_type?,
  difficulty: "easy" | "medium" | "hard", environment: "indoor" | "outdoor",
  room?, photo_url?, accent, watering_interval_days, light?, care_plan?,
  climate_fit_score?: 0..10, climate_fit_note?, created_at
}
PlantDetail  = Plant & { status: WateringStatus, last_watered_at?, weather? }
PlantSummary = { id, common_name, room?, environment, photo_url?, accent, status }
PlantList    = { plants: PlantSummary[], counts: { total, need_water } }

WateringResult = { watering: { id, plant_id, watered_at }, status: WateringStatus }
Heatmap = {
  start: date, end: date,
  days: { date, state: "on_time" | "late" | "missed" | "not_due" }[],
  stats: { on_time_pct, current_streak, missed }
}

ReminderUpdate = { time, interval_days, adjust_for_weather, enabled }
Reminder       = ReminderUpdate & { plant_id, ai_suggestion?: { interval_days, text } }

Task      = PlantSummary & { watered_today: boolean }
Dashboard = { date, streak_days, due_today_total, done_today, weather?, next_up?: PlantSummary, tasks: Task[] }

UploadUrl       = { path, signed_upload_url }   // PUT the compressed image to signed_upload_url
IdentifyRequest = { photo_path, environment, lat?, lon?, city?, country?, scan_id? }  // scan_id = regenerate
```

## Computed values (never stored)

- **Next due date** = (last watering, or the date the plant was added if never watered) + `watering_interval_days`.
- **Status:** due date before today → `overdue` (days = how late); due today → `due_today`; due later → `upcoming` (days = how long until due). "Thirsty" = `overdue` or `due_today`.
- **Heatmap day states**, worked out from each plant's schedule:
  - `on_time`: watered on or before the due date.
  - `late`: watered after the due date.
  - `missed`: the due date plus 1 day of grace passed with no watering. The cell is marked on the due date.
  - `not_due`: every other day.
- **Streak:** consecutive days, ending today, with no overdue plant.

## `POST /v1/identify` — Server-Sent Events

Each event arrives as `event: <type>\ndata: <json>\n\n`. Mobile renders the Analyzing checklist from the `step` events, then the Result screen.

| Event | Data |
|---|---|
| `step` | `{id: "read_leaf" \| "identify" \| "weather" \| "care_plan", state: "started" \| "done"}` |
| `result` | `{scan_id, plant: {common_name, scientific_name, plant_type, confidence, photo_url?}, difficulty, weather: Weather, climate_fit: {score, explanation}, watering_interval_days, light, chips: string[]}` |
| `care_plan_delta` | `{text}`: append to the care plan |
| `done` | `{scan_id}` |
| `error` | `{code: "not_a_plant" \| "low_confidence" \| "upstream_error", message}` |

Order:
1. `step read_leaf` started/done
2. `step identify` started/done
3. `step weather` started/done
4. `step care_plan` started
5. `result`
6. `care_plan_delta` × N
7. `step care_plan` done
8. `done`

An `error` event can replace the rest of the stream at any point.

- "Add to My Plants" = `POST /v1/plants {scan_id}`.
- "Regenerate" = `POST /v1/identify` again, with the same `scan_id`.
- The event models are listed in the OpenAPI `components.schemas` (`StepEvent`, `ResultEvent`, …), so mobile gets their types.

## Changing the contract

1. Edit the Pydantic models (and the mock fixtures) in `apps/api`.
2. Export the spec: `cd apps/api && python -m verdant_api.export_openapi`.
3. Regenerate the mobile types: `cd apps/mobile && npm run gen:api`.
4. Update this file. Commit all of it in one PR. CI fails if `openapi.json` or `schema.d.ts` are out of date.
