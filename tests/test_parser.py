import pytest

from loader import parse_rows


def test_good_file(fixture_dir):
    assert parse_rows(fixture_dir / "good.csv") == [("ST-01", 3)]


# Add your missing-field test below. Keep test_good_file.
