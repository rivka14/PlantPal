import json

import verdant_api.routers.identify as identify_router
from verdant_api.mocks.identify_stream import mock_identify_stream


def _parse(raw: str) -> list[tuple[str, dict]]:
    events = []
    for block in raw.strip().split("\n\n"):
        lines = dict(line.split(": ", 1) for line in block.splitlines())
        events.append((lines["event"], json.loads(lines["data"])))
    return events


def test_identify_stream_order(client, monkeypatch):
    monkeypatch.setattr(
        identify_router, "mock_identify_stream", lambda req: mock_identify_stream(req, delay=0)
    )
    res = client.post(
        "/v1/identify",
        json={"photo_path": "u/p.jpg", "environment": "indoor", "city": "Haifa"},
    )
    assert res.status_code == 200
    assert res.headers["content-type"].startswith("text/event-stream")
    events = _parse(res.text)
    names = [e for e, _ in events]

    steps = [(d["id"], d["state"]) for e, d in events if e == "step"]
    assert [s for s, st in steps if st == "started"] == [
        "read_leaf",
        "identify",
        "weather",
        "care_plan",
    ]
    assert names.index("result") < names.index("care_plan_delta")
    assert names[-1] == "done"
    result = next(d for e, d in events if e == "result")
    assert result["weather"]["city"] == "Haifa"
    assert result["climate_fit"]["score"] == 9
