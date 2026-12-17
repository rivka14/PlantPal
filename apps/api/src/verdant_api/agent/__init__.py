"""Pydantic AI agent (Gemini) that turns identification + weather into the result card
and a streamed care plan.

TODO(phase 2): build the agent with model `settings.gemini_model`; tools: identify_plant
(PlantIdentifier), get_weather (Open-Meteo); structured output -> ResultEvent fields; stream
care-plan text as `care_plan_delta` events; persist the result to `scans`.
"""
