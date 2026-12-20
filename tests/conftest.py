import os
from pathlib import Path

import psycopg
import pytest

ROOT = Path(__file__).resolve().parent.parent
ADMIN_URL = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/postgres")
TEST_DB = "sql_drills_test"


def _url_for(database: str) -> str:
    base, _, _ = ADMIN_URL.rpartition("/")
    return f"{base}/{database}"


@pytest.fixture(scope="session")
def conn():
    with psycopg.connect(ADMIN_URL, autocommit=True) as admin:
        admin.execute(f"DROP DATABASE IF EXISTS {TEST_DB}")
        admin.execute(f"CREATE DATABASE {TEST_DB} TEMPLATE template0 ENCODING 'UTF8' LC_COLLATE 'C' LC_CTYPE 'C'")
    with psycopg.connect(_url_for(TEST_DB), autocommit=True) as connection:
        for name in ("schema.sql", "seed.sql", "indexes.sql"):
            connection.execute((ROOT / "db" / name).read_text(encoding="utf-8"))
        yield connection
    with psycopg.connect(ADMIN_URL, autocommit=True) as admin:
        admin.execute(f"DROP DATABASE IF EXISTS {TEST_DB}")


@pytest.fixture
def run(conn):
    def _run(exercise: str) -> list[tuple]:
        sql = (ROOT / "exercises" / f"{exercise}.sql").read_text(encoding="utf-8")
        return [tuple(str(value) for value in row) for row in conn.execute(sql).fetchall()]

    return _run
