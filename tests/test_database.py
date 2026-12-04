from loader import parse_rows, write_rows


def test_repeat_load_does_not_duplicate(fixture_dir, db_conn):
    rows = parse_rows(fixture_dir / "good.csv")
    write_rows(db_conn, rows)
    write_rows(db_conn, rows)
    assert db_conn.execute(
        "SELECT station_id, measure FROM pg_temp.lab_records ORDER BY station_id"
    ).fetchall() == [("ST-01", 3)]


def test_same_key_updates_measure(fixture_dir, db_conn):
    rows = parse_rows(fixture_dir / "good.csv")
    write_rows(db_conn, rows)
    write_rows(db_conn, [("ST-01", 5)])
    assert db_conn.execute(
        "SELECT station_id, measure FROM pg_temp.lab_records ORDER BY station_id"
    ).fetchall() == [("ST-01", 5)]
