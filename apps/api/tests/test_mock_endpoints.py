def _first_plant_id(client) -> str:
    return client.get("/v1/plants").json()["plants"][0]["id"]


def test_plants_list_and_filters(client):
    body = client.get("/v1/plants").json()
    assert body["counts"]["total"] == 6
    thirsty = client.get("/v1/plants", params={"filter": "thirsty"}).json()["plants"]
    assert thirsty and all(p["status"]["kind"] in ("overdue", "due_today") for p in thirsty)
    outdoor = client.get("/v1/plants", params={"filter": "outdoor"}).json()["plants"]
    assert all(p["environment"] == "outdoor" for p in outdoor)


def test_plant_detail_and_404(client):
    pid = _first_plant_id(client)
    assert client.get(f"/v1/plants/{pid}").json()["common_name"] == "Monstera"
    res = client.get("/v1/plants/00000000-0000-0000-0000-00000000dead")
    assert res.status_code == 404
    assert res.json() == {"error": {"code": "not_found", "message": "Plant not found"}}


def test_add_from_scan(client):
    res = client.post(
        "/v1/plants", json={"scan_id": "11111111-1111-1111-1111-111111111111", "room": "Office"}
    )
    assert res.status_code == 201
    assert res.json()["room"] == "Office"


def test_water_and_heatmap(client):
    pid = _first_plant_id(client)
    res = client.post(f"/v1/plants/{pid}/waterings", json={})
    assert res.status_code == 201
    assert res.json()["status"]["kind"] == "upcoming"
    heat = client.get(f"/v1/plants/{pid}/heatmap", params={"weeks": 17}).json()
    assert len(heat["days"]) == 17 * 7


def test_dashboard_and_reminder(client):
    dash = client.get("/v1/dashboard").json()
    assert dash["tasks"]
    pid = _first_plant_id(client)
    rem = client.put(
        f"/v1/plants/{pid}/reminder",
        json={"time": "18:00", "interval_days": 5, "adjust_for_weather": False, "enabled": True},
    ).json()
    assert rem["interval_days"] == 5


def test_validation_error_shape(client):
    res = client.get("/v1/weather", params={"lat": 999, "lon": 0})
    assert res.status_code == 422
    assert res.json()["error"]["code"] == "validation_error"
