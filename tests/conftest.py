import os
from pathlib import Path

import psycopg
import pytest

LAB_URL = "postgresql://lab:lab@127.0.0.1:5546/pipeline_lab"


@pytest.fixture
def fixture_dir():
    return Path(__file__).parent / "fixtures"


@pytest.fixture
def db_conn():
    url = os.getenv("LAB_DATABASE_URL")
    if not url:
        pytest.fail("Set LAB_DATABASE_URL to the disposable lab database")
    if url != LAB_URL:
        pytest.fail("Use the exact local LAB_DATABASE_URL shown in the README")
    with psycopg.connect(url, hostaddr="127.0.0.1") as conn:
        # pg_temp belongs to this session; no permanent table is created.
        conn.execute("CREATE TEMP TABLE lab_records (station_id text PRIMARY KEY, measure integer NOT NULL)")
        try:
            yield conn
        finally:
            conn.rollback()
