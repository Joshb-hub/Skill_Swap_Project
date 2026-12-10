import os
import sqlite3
import subprocess
import sys
from pathlib import Path


def test_initial_alembic_revision_upgrades_a_fresh_sqlite_database(tmp_path):
    backend_dir = Path(__file__).resolve().parents[1]
    database_path = tmp_path / "migration-check.db"
    environment = os.environ.copy()
    environment["DATABASE_URL"] = f"sqlite+aiosqlite:///{database_path.as_posix()}"

    result = subprocess.run(
        [sys.executable, "-m", "alembic", "upgrade", "head"],
        cwd=backend_dir,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr

    check_result = subprocess.run(
        [sys.executable, "-m", "alembic", "check"],
        cwd=backend_dir,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert check_result.returncode == 0, check_result.stdout + check_result.stderr

    with sqlite3.connect(database_path) as connection:
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }

    assert {
        "users",
        "profiles",
        "skill_categories",
        "skill_swap_requests",
        "skill_swaps",
        "conversations",
        "messages",
        "learning_progress",
        "learning_sessions",
        "reviews",
        "notifications",
        "user_blocks",
        "user_reports",
        "refresh_tokens",
    }.issubset(tables)


def test_local_sqlite_startup_initializes_schema(tmp_path):
    backend_dir = Path(__file__).resolve().parents[1]
    database_path = tmp_path / "local-development.db"
    environment = os.environ.copy()
    environment["ENVIRONMENT"] = "development"
    environment["DATABASE_URL"] = f"sqlite+aiosqlite:///{database_path.as_posix()}"
    script = """
import asyncio
from sqlalchemy import inspect
import app.models
from app.core.database import engine, init_db

async def main():
    await init_db()
    async with engine.connect() as connection:
        has_users = await connection.run_sync(lambda conn: inspect(conn).has_table('users'))
        assert has_users
    await engine.dispose()

asyncio.run(main())
"""

    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=backend_dir,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert database_path.exists()
