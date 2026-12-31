"""Security regression tests; use only synthetic data and a disposable /tmp SQLite DB."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
from pydantic import ValidationError

BACKEND_DIR = Path(__file__).resolve().parents[1]
REPO_DIR = BACKEND_DIR.parent
sys.path.insert(0, str(BACKEND_DIR))

_TEST_DIR = Path(tempfile.mkdtemp(prefix="tianora-security-tests-"))
os.environ["AUTH_SECRET"] = "test-only-secret-not-for-deployment-" + ("x" * 32)
os.environ["ADMIN_USERNAME"] = "test-admin"
os.environ["ADMIN_PASSWORD"] = "test-only-admin-password-12345"
os.environ["DB_PATH"] = str(_TEST_DIR / "test.db")
os.environ["CORS_ORIGINS"] = "http://testserver"
os.environ["ALLOW_DANGEROUS_CLEAR"] = "false"

from fastapi.testclient import TestClient  # noqa: E402

from app.config import Settings  # noqa: E402
from app.database import engine  # noqa: E402
from app.main import _RATE_BUCKETS, app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client
    engine.dispose()
    shutil.rmtree(_TEST_DIR, ignore_errors=True)


def test_missing_auth_secrets_reject_settings_startup():
    env = os.environ.copy()
    for key in ("AUTH_SECRET", "ADMIN_USERNAME", "ADMIN_PASSWORD"):
        env.pop(key, None)
    env["PYTHONPATH"] = str(BACKEND_DIR)
    result = subprocess.run(
        [sys.executable, "-c", "from app.config import Settings; Settings(_env_file=None)"],
        cwd=BACKEND_DIR,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "AUTH_SECRET" in result.stderr
    assert "ADMIN_USERNAME" in result.stderr
    assert "ADMIN_PASSWORD" in result.stderr


@pytest.mark.parametrize(
    "invalid_origin",
    [
        "*",
        "https://*.example.com",
        "https://example.com/path",
        "https://user:pass@example.com",
        "ftp://example.com",
        "https://example.com?mode=test",
        "https://example.com#fragment",
        "https://example.com,",
    ],
)
def test_invalid_cors_origins_are_rejected(invalid_origin):
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            AUTH_SECRET="x" * 48,
            ADMIN_USERNAME="test-admin",
            ADMIN_PASSWORD="test-only-admin-password",
            CORS_ORIGINS=invalid_origin,
        )


def test_exact_http_and_https_origins_are_accepted():
    settings = Settings(
        _env_file=None,
        AUTH_SECRET="x" * 48,
        ADMIN_USERNAME="test-admin",
        ADMIN_PASSWORD="test-only-admin-password",
        CORS_ORIGINS="https://portal.example.test,http://localhost:8099",
    )
    assert settings.cors_origins == [
        "https://portal.example.test",
        "http://localhost:8099",
    ]


def test_submission_ignores_client_identifier_and_public_response_is_minimal(client):
    client_number = "CLIENT-SUPPLIED-IDENTIFIER"
    response = client.post(
        "/api/v1/entry-exit",
        json={
            "tracking_number": client_number,
            "type": "entry",
            "holder_name": "Synthetic Test Person",
            "submitted_at": "2026-01-01T00:00:00Z",
            "data": {
                "fPassport": "SYNTHETIC-PASSPORT-0001",
                "fName": "Synthetic Test Person",
                "fNationality": "Exampleland",
                "fEmail": "test@example.invalid",
                "fPhone": "+000-000-0000",
                "fAddress": "Synthetic Test Address",
            },
        },
    )
    assert response.status_code == 200, response.text
    tracking_number = response.json()["tracking_number"]
    assert tracking_number != client_number
    assert tracking_number.startswith("TIA-ENTRY-")
    suffix = tracking_number.rsplit("-", 1)[-1]
    assert len(suffix) == 32
    assert all(char in "0123456789ABCDEF" for char in suffix)

    lookup = client.get("/api/v1/records/" + tracking_number)
    assert lookup.status_code == 200, lookup.text
    body = lookup.json()
    assert set(body) == {"tracking_number", "type", "submitted_at", "status"}
    serialized = str(body)
    for forbidden in ("Synthetic Test Person", "SYNTHETIC-PASSPORT-0001", "test@example.invalid", "Synthetic Test Address"):
        assert forbidden not in serialized


def test_malformed_bearer_token_is_unauthorized(client):
    response = client.get(
        "/api/v1/admin/me",
        headers={"Authorization": "Bearer definitely.not.a.valid.token"},
    )
    assert response.status_code == 401


def test_dangerous_clear_is_disabled_by_default(client):
    _RATE_BUCKETS.clear()
    login = client.post(
        "/api/v1/admin/login",
        json={"username": "test-admin", "password": "test-only-admin-password-12345"},
    )
    assert login.status_code == 200, login.text
    token = login.json()["token"]
    response = client.post(
        "/api/v1/admin/danger/clear",
        headers={"Authorization": "Bearer " + token},
        json={"confirmation": "CLEAR_SYNTHETIC_DATA"},
    )
    assert response.status_code == 404


def test_registration_rate_limit_triggers(client):
    _RATE_BUCKETS.clear()
    responses = [
        client.post("/api/v1/auth/register", json={})
        for _ in range(6)
    ]
    assert all(response.status_code == 422 for response in responses[:5])
    assert responses[5].status_code == 429
