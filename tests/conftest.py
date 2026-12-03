import os
from pathlib import Path

import psycopg
import pytest


@pytest.fixture
def fixture_dir():
    return Path(__file__).parent / "fixtures"


@pytest.fixture
def db_conn():
    url = os.getenv("LAB_DATABASE_URL")
    if not url:
        pytest.fail("Set LAB_DATABASE_URL to the disposable lab database")
    with psycopg.connect(url) as conn:
        # pg_temp belongs to this session; no permanent table is created.
        conn.execute("CREATE TEMP TABLE lab_records (station_id text PRIMARY KEY, measure integer NOT NULL)")
        try:
            yield conn
        finally:
            conn.rollback()
