import pytest
from fastapi.testclient import TestClient

from verdant_api.config import Settings, get_settings
from verdant_api.main import create_app


@pytest.fixture
def client() -> TestClient:
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: Settings(mock_mode=True, _env_file=None)
    return TestClient(app)


@pytest.fixture
def real_client() -> TestClient:
    """MOCK_MODE off: auth is enforced and unimplemented endpoints return 501."""
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: Settings(
        mock_mode=False, supabase_jwt_secret="test-secret-at-least-32-bytes-long!!", _env_file=None
    )
    return TestClient(app)
