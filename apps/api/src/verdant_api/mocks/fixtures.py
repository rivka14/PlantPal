"""Fixture data matching the Fresh Mint design, served when MOCK_MODE=true."""

from datetime import UTC, date, datetime, time, timedelta
from uuid import UUID

from verdant_api.auth import DEMO_USER_ID
from verdant_api.schemas.common import Accent, Difficulty, Environment
from verdant_api.schemas.dashboard import Dashboard, Task
from verdant_api.schemas.plants import Plant, PlantDetail, PlantSummary
from verdant_api.schemas.profile import Profile
from verdant_api.schemas.reminders import AiSuggestion, Reminder
from verdant_api.schemas.waterings import Heatmap, HeatmapDay, HeatmapState, HeatmapStats
from verdant_api.schemas.weather import GeocodeResult, Weather
from verdant_api.services.watering import needs_water, watering_status

WEATHER = Weather(
    city="Tel Aviv", temp_c=24, humidity_pct=62, rain_7d_mm=0, summary="Dry week, warm afternoons"
)

PROFILE = Profile(
    id=DEMO_USER_ID,
    display_name="Demo",
    country="Israel",
    city="Tel Aviv",
    lat=32.0853,
    lon=34.7818,
    timezone="Asia/Jerusalem",
)

# (name, scientific, type, room, env, accent, interval, days since last watering, difficulty)
_SEED = [
    (
        "Monstera",
        "Monstera deliciosa",
        "Tropical foliage",
        "Living room",
        "indoor",
        "green",
        4,
        4,
        "easy",
    ),
    ("Basil", "Ocimum basilicum", "Herb", "Balcony", "outdoor", "yellow", 2, 3, "medium"),
    ("Snake plant", "Dracaena trifasciata", "Succulent", "Bedroom", "indoor", "sky", 14, 8, "easy"),
    ("Pothos", "Epipremnum aureum", "Trailing vine", "Kitchen", "indoor", "pink", 7, 7, "easy"),
    ("Fiddle-leaf fig", "Ficus lyrata", "Tropical tree", "Office", "indoor", "lilac", 7, 5, "hard"),
    ("Rosemary", "Salvia rosmarinus", "Herb", "Balcony", "outdoor", "green", 5, 2, "easy"),
]


def _id(n: int) -> UUID:
    return UUID(f"00000000-0000-0000-0001-{n:012d}")


def _today() -> date:
    return date.today()


def plants() -> list[PlantDetail]:
    today = _today()
    out = []
    for i, (name, sci, ptype, room, env, accent, interval, since, diff) in enumerate(_SEED, 1):
        added = today - timedelta(days=120)
        last = today - timedelta(days=since)
        out.append(
            PlantDetail(
                id=_id(i),
                common_name=name,
                scientific_name=sci,
                plant_type=ptype,
                difficulty=Difficulty(diff),
                environment=Environment(env),
                room=room,
                watering_interval_days=interval,
                light="Bright, indirect",
                care_plan=f"Water every {interval} days; let the top 3 cm of soil dry out.",
                climate_fit_score=9,
                climate_fit_note="Warm, humid air suits it indoors.",
                accent=Accent(accent),
                photo_url=None,
                created_at=datetime.combine(added, time(10), tzinfo=UTC),
                status=watering_status(last, added, interval, today),
                last_watered_at=datetime.combine(last, time(8), tzinfo=UTC),
                weather=WEATHER,
            )
        )
    return out


def plant(plant_id: UUID) -> PlantDetail | None:
    return next((p for p in plants() if p.id == plant_id), None)


def summary(p: PlantDetail) -> PlantSummary:
    return PlantSummary(
        id=p.id,
        common_name=p.common_name,
        room=p.room,
        environment=p.environment,
        photo_url=p.photo_url,
        accent=p.accent,
        status=p.status,
    )


def as_plant(p: PlantDetail) -> Plant:
    return Plant.model_validate(p.model_dump(exclude={"status", "last_watered_at", "weather"}))


def dashboard() -> Dashboard:
    ps = plants()
    due = [p for p in ps if needs_water(p.status)]
    upcoming = sorted((p for p in ps if not needs_water(p.status)), key=lambda p: p.status.days)
    done = upcoming[:1]  # pretend one plant was already watered today
    tasks = [Task(**summary(p).model_dump(), watered_today=False) for p in due]
    tasks += [Task(**summary(p).model_dump(), watered_today=True) for p in done]
    return Dashboard(
        date=_today(),
        streak_days=12,
        due_today_total=len(tasks),
        done_today=len(done),
        weather=WEATHER,
        next_up=summary(upcoming[1]) if len(upcoming) > 1 else None,
        tasks=tasks,
    )


def heatmap(weeks: int) -> Heatmap:
    end = _today()
    start = end - timedelta(days=weeks * 7 - 1)
    pattern = [HeatmapState.not_due] * 3 + [HeatmapState.on_time]
    days = []
    for i in range(weeks * 7):
        state = pattern[i % 4]
        if i % 23 == 0 and state == HeatmapState.on_time:
            state = HeatmapState.late
        if i % 37 == 3:
            state = HeatmapState.missed
        days.append(HeatmapDay(date=start + timedelta(days=i), state=state))
    return Heatmap(
        start=start,
        end=end,
        days=days,
        stats=HeatmapStats(on_time_pct=72, current_streak=1, missed=3),
    )


def reminder(plant_id: UUID) -> Reminder:
    return Reminder(
        plant_id=plant_id,
        time=time(8, 0),
        interval_days=4,
        adjust_for_weather=True,
        enabled=True,
        ai_suggestion=AiSuggestion(
            interval_days=4, text="AI suggests every 4 days for Tel Aviv now"
        ),
    )


GEOCODE = [
    GeocodeResult(name="Tel Aviv", country="Israel", lat=32.0853, lon=34.7818),
    GeocodeResult(name="Jerusalem", country="Israel", lat=31.7683, lon=35.2137),
]
