"""Mock /v1/identify SSE stream with realistic pacing."""

import asyncio
from collections.abc import AsyncIterator
from uuid import uuid4

from pydantic import BaseModel

from verdant_api.mocks.fixtures import WEATHER
from verdant_api.schemas.common import Difficulty
from verdant_api.schemas.identify import (
    CarePlanDeltaEvent,
    ClimateFit,
    DoneEvent,
    IdentifiedPlant,
    IdentifyRequest,
    ResultEvent,
    StepEvent,
    StepId,
)

CARE_PLAN = (
    "Water every 4 days while it stays this warm, once the top 3 cm of soil is dry. "
    "An east window is ideal — bright, indirect light, no harsh afternoon sun. "
    "Wipe the leaves monthly and feed every 4 weeks in spring and summer."
)


def sse(event: str, data: BaseModel) -> str:
    return f"event: {event}\ndata: {data.model_dump_json()}\n\n"


async def mock_identify_stream(req: IdentifyRequest, delay: float = 0.6) -> AsyncIterator[str]:
    scan_id = req.scan_id or uuid4()
    city = req.city or WEATHER.city

    for step in StepId:
        yield sse("step", StepEvent(id=step, state="started"))
        await asyncio.sleep(delay)
        if step is StepId.care_plan:
            yield sse(
                "result",
                ResultEvent(
                    scan_id=scan_id,
                    plant=IdentifiedPlant(
                        common_name="Monstera",
                        scientific_name="Monstera deliciosa",
                        plant_type="Tropical foliage",
                        confidence=0.94,
                    ),
                    difficulty=Difficulty.easy,
                    weather=WEATHER.model_copy(update={"city": city}),
                    climate_fit=ClimateFit(
                        score=9,
                        explanation=f"Great fit for the {city} climate. Warm, humid air suits it "
                        "indoors. Keep it out of harsh afternoon sun.",
                    ),
                    watering_interval_days=4,
                    light="Bright, indirect",
                    chips=["Every 4 days", "Bright, indirect"],
                ),
            )
            for word in CARE_PLAN.split(" "):
                yield sse("care_plan_delta", CarePlanDeltaEvent(text=word + " "))
                await asyncio.sleep(delay / 20)
        yield sse("step", StepEvent(id=step, state="done"))

    yield sse("done", DoneEvent(scan_id=scan_id))
