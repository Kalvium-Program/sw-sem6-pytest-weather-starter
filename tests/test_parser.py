import pytest

from loader import parse_rows


def test_good_file(fixture_dir):
    assert parse_rows(fixture_dir / "good.csv") == [("ST-01", 3)]


def test_explicit_zero_is_valid(fixture_dir):
    assert parse_rows(fixture_dir / "zero.csv") == [("ST-01", 0)]


# Add your missing-field test below. Keep both supplied tests.
