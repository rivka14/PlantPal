# Verdant — project kickoff

We're two developers building **Verdant**, a plant-care mobile app, in this repo, with AI assistance. The design is in `design-fresh-mint.png` (in this folder). Read it before planning.

## What the app does
- Photograph a plant → AI identifies it → user gives city/country (or GPS) and indoor/outdoor → app checks local weather.
- An AI-generated result card shows the plant's name, difficulty, climate fit, and a care plan.
- My Plants, a plant page with an "I watered it" button and a GitHub-style watering heatmap, watering reminders, and a home dashboard.
- No chat in the MVP; a "Health" mode may come later.

## Stack (decided)
- **Mobile:** Expo + Expo Router + TypeScript + NativeWind.
- **API:** Python + FastAPI + Pydantic AI.
- **Services:** PlantNet (identification), Gemini (LLM), Open-Meteo (weather), Supabase (DB, auth, photo storage).
- **Deploy:** Render for the API, EAS for the app.

## What I need from you
1. **Plan only. Don't write code yet.**
2. Propose the repo structure, DB schema, and API contract.
3. Break the work into phases (setup → basics → AI flow → polish), and each phase into small tasks.
4. Split each feature into a `mobile` task (Dev A) and an `api` task (Dev B), so we can work in parallel against a mocked API.
5. Show me the plan and wait for my approval. Then we'll scaffold the repo and create GitHub issues.
