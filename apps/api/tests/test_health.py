def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_openapi_lists_contract_paths(client):
    paths = client.get("/openapi.json").json()["paths"]
    for p in [
        "/v1/me",
        "/v1/dashboard",
        "/v1/plants",
        "/v1/plants/{plant_id}",
        "/v1/plants/{plant_id}/waterings",
        "/v1/plants/{plant_id}/heatmap",
        "/v1/plants/{plant_id}/reminder",
        "/v1/photos/upload-url",
        "/v1/weather",
        "/v1/geocode",
        "/v1/identify",
    ]:
        assert p in paths, p
