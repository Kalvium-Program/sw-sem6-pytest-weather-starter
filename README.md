# Test the rain loader with Pytest

Python 3.12, Git, and Docker Compose v2. Checked-in CSV fixtures; no live source.

From the repository root on macOS/Linux or in WSL2 Ubuntu (Windows; enable Docker Desktop's WSL integration):

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
docker compose up -d --wait
export LAB_DATABASE_URL=postgresql://lab:lab@127.0.0.1:5546/pipeline_lab
```

This local-only credential belongs to the disposable lab container. Never point
`LAB_DATABASE_URL` at a class project or shared database. Keep the same shell
open, or activate the environment and export the variable again in a new shell.
After the lab, stop this repo's service with `docker compose down`.

The input contract requires `station_id` and `rain_mm`. An explicit zero is a
measurement; a blank required measure is invalid. The starter gets that rule
wrong. Write a test on `tests/fixtures/missing_measure.csv`, see it fail, then
fix the loader to raise `ValueError("rain_mm is required")` for a blank value.

```bash
python -m pytest -q tests/test_parser.py
python -m pytest -q
```

The supplied database test writes the same valid fixture twice and reads back the
exact rows from a session-local PostgreSQL temporary table. It does not test
cross-transaction durability or production permissions. Do not change the
fixtures or the supplied database test.
