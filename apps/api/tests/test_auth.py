import time

import jwt


def _token(secret: str, sub: str = "6f1c1f0e-0000-4000-8000-000000000001") -> str:
    claims = {"sub": sub, "aud": "authenticated", "exp": int(time.time()) + 60}
    return jwt.encode(claims, secret, algorithm="HS256")


def test_missing_token_is_401_when_not_mocked(real_client):
    res = real_client.get("/v1/dashboard")
    assert res.status_code == 401
    assert res.json()["error"]["code"] == "unauthorized"


def test_bad_token_is_401(real_client):
    headers = {"Authorization": f"Bearer {_token('wrong-secret-also-32-bytes-long!!!!')}"}
    assert real_client.get("/v1/dashboard", headers=headers).status_code == 401


def test_valid_token_reaches_unimplemented_endpoint(real_client):
    headers = {"Authorization": f"Bearer {_token('test-secret-at-least-32-bytes-long!!')}"}
    res = real_client.get("/v1/dashboard", headers=headers)
    assert res.status_code == 501
    assert res.json()["error"]["code"] == "not_implemented"
