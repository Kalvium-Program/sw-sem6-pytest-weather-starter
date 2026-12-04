import csv


def parse_rows(path):
    with path.open(newline="", encoding="utf-8") as source:
        rows = []
        for row in csv.DictReader(source):
            station_id = (row.get("station_id") or "").strip()
            if not station_id:
                raise ValueError("station_id is required")
            rain_mm = int((row.get("rain_mm") or "0").strip() or "0")
            rows.append((station_id, rain_mm))
        return rows


def write_rows(conn, rows):
    with conn.cursor() as cur:
        cur.executemany(
            """INSERT INTO pg_temp.lab_records (station_id, measure)
               VALUES (%s, %s)
               ON CONFLICT (station_id) DO UPDATE SET measure = EXCLUDED.measure""",
            rows,
        )
