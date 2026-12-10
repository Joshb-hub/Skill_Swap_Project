import os
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.core.config import DEVELOPMENT_SECRET_KEY, Settings


def test_local_configuration_keeps_sqlite_fallback():
    settings = Settings(
        _env_file=None,
        ENVIRONMENT="development",
        DATABASE_URL="",
    )

    assert settings.effective_database_url == "sqlite+aiosqlite:///./skillswap.db"


@pytest.mark.parametrize(
    "overrides",
    [
        {"DATABASE_URL": ""},
        {
            "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
            "SECRET_KEY": "",
        },
        {"DATABASE_URL": "sqlite+aiosqlite:///./skillswap.db"},
        {
            "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
            "SECRET_KEY": DEVELOPMENT_SECRET_KEY,
        },
        {
            "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
            "SECRET_KEY": "x" * 40,
            "DEBUG": True,
        },
        {
            "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
            "SECRET_KEY": "x" * 40,
            "DEBUG": False,
            "CORS_ORIGINS": "*",
        },
        {
            "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
            "SECRET_KEY": "x" * 40,
            "DEBUG": False,
            "CORS_ORIGINS": "http://skillswap.example",
        },
    ],
)
def test_production_configuration_rejects_unsafe_values(overrides):
    values = {
        "_env_file": None,
        "ENVIRONMENT": "production",
        "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
        "SECRET_KEY": "s" * 48,
        "DEBUG": False,
        "CORS_ORIGINS": "https://skillswap.example",
    }
    values.update(overrides)

    with pytest.raises(ValidationError, match="Invalid production configuration"):
        Settings(**values)


def test_production_configuration_accepts_explicit_secure_values():
    settings = Settings(
        _env_file=None,
        ENVIRONMENT="production",
        DATABASE_URL="postgresql+asyncpg://app:secret@db.example/skillswap",
        SECRET_KEY="s" * 48,
        DEBUG=False,
        CORS_ORIGINS="https://skillswap.example,https://www.skillswap.example",
    )

    assert settings.ENVIRONMENT == "production"
    assert settings.cors_origins_list == [
        "https://skillswap.example",
        "https://www.skillswap.example",
    ]


@pytest.mark.parametrize(
    "missing_value",
    ["DATABASE_URL", "SECRET_KEY"],
)
def test_production_configuration_import_fails_safely_when_required_value_missing(missing_value):
    backend_dir = Path(__file__).resolve().parents[1]
    environment = os.environ.copy()
    environment.update(
        {
            "ENVIRONMENT": "production",
            "DATABASE_URL": "postgresql+asyncpg://app:secret@db.example/skillswap",
            "SECRET_KEY": "s" * 48,
            "DEBUG": "false",
            "CORS_ORIGINS": "https://skillswap.example",
        }
    )
    environment[missing_value] = ""

    result = subprocess.run(
        [sys.executable, "-c", "import app.core.config"],
        cwd=backend_dir,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode != 0
    assert "Invalid production configuration" in result.stderr
