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

The row contract requires `station_id` and `rain_mm`. Explicit zero is valid;
a blank required measure is not. The starter incorrectly turns blanks into zero.
The checked-in fixtures each contain one row. This exercise does not validate
entire files (for example, empty deliveries or CSV structure).

Add one test using `tests/fixtures/missing_measure.csv`, see it fail with
`DID NOT RAISE`, then fix the loader to raise `ValueError("rain_mm is required")`
for a blank or missing value on a row. Keep both supplied parser tests,
including the one that protects explicit zero.

```bash
python -m pytest -q --tb=short tests/test_parser.py
python -m pytest -q -v
```

Expect `1 failed, 2 passed` before the fix, then `3 passed` for the parser
and `5 passed` in the full suite. Two supplied PostgreSQL tests use temporary
tables: identical replay leaves one row with 3; writing the same key
with a new value leaves one row with 5. Both tests roll back. They do
not test committed durability, concurrency, or production permissions.
Keep the fixtures and both supplied database tests unchanged.

The test fixture accepts only the exact local URL above. That checks the
configured destination, not the identity of the process listening on port
5546. Confirm this lab's `db` service is running with `docker compose ps`.
