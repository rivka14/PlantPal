from pydantic import BaseModel


class Weather(BaseModel):
    city: str
    temp_c: float
    humidity_pct: int
    rain_7d_mm: float
    summary: str


class GeocodeResult(BaseModel):
    name: str
    country: str
    lat: float
    lon: float
