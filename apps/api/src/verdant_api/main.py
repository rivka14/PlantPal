from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic.json_schema import models_json_schema

from verdant_api.config import get_settings
from verdant_api.errors import install_error_handlers
from verdant_api.routers import (
    dashboard,
    health,
    identify,
    me,
    photos,
    plants,
    reminders,
    waterings,
    weather,
)
from verdant_api.schemas.identify import (
    CarePlanDeltaEvent,
    DoneEvent,
    ErrorEvent,
    ResultEvent,
    StepEvent,
)


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="Verdant API",
        version="0.1.0",
        description="Plant-care API. Contract: docs/api-contract.md. "
        "With MOCK_MODE=true every endpoint returns fixtures.",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[o.strip() for o in settings.cors_origins.split(",")],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    install_error_handlers(app)
    for r in (health, me, dashboard, plants, waterings, reminders, photos, weather, identify):
        app.include_router(r.router)
    _add_stream_schemas(app)
    return app


def _add_stream_schemas(app: FastAPI) -> None:
    """Publish the /v1/identify SSE event models in OpenAPI so mobile gets generated types."""
    default_openapi = app.openapi
    events = [StepEvent, ResultEvent, CarePlanDeltaEvent, DoneEvent, ErrorEvent]

    def openapi() -> dict:
        if app.openapi_schema:
            return app.openapi_schema
        schema = default_openapi()
        _, defs = models_json_schema(
            [(m, "serialization") for m in events], ref_template="#/components/schemas/{model}"
        )
        schema["components"]["schemas"].update(defs["$defs"])
        app.openapi_schema = schema
        return schema

    app.openapi = openapi


app = create_app()
