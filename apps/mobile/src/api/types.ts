// Friendly aliases over the generated OpenAPI types (src/api/schema.d.ts — run `npm run gen:api`).
import type { components } from "./schema";

type S = components["schemas"];

export type Plant = S["Plant"];
export type PlantDetail = S["PlantDetail"];
export type PlantSummary = S["PlantSummary"];
export type PlantList = S["PlantList"];
export type WateringStatus = S["WateringStatus"];
export type WateringResult = S["WateringResult"];
export type Heatmap = S["Heatmap"];
export type HeatmapState = S["HeatmapState"];
export type Dashboard = S["Dashboard"];
export type Task = S["Task"];
export type Reminder = S["Reminder"];
export type ReminderUpdate = S["ReminderUpdate"];
export type Weather = S["Weather"];
export type GeocodeResult = S["GeocodeResult"];
export type Profile = S["Profile"];
export type UploadUrl = S["UploadUrl"];
export type IdentifyRequest = S["IdentifyRequest"];

/** SSE events from POST /v1/identify (the stream isn't described by OpenAPI). */
export type IdentifyEvent =
  | { event: "step"; data: S["StepEvent"] }
  | { event: "result"; data: S["ResultEvent"] }
  | { event: "care_plan_delta"; data: S["CarePlanDeltaEvent"] }
  | { event: "done"; data: S["DoneEvent"] }
  | { event: "error"; data: S["ErrorEvent"] };
