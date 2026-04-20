import pytest

from killstats_scraper.parser import parse_int, parse_row


def test_parse_int() -> None:
    assert parse_int("2.143") == 2143


def test_parse_int_invalid() -> None:
    with pytest.raises(RuntimeError):
        parse_int("abc")


def test_parse_row() -> None:
    row = ["Dragon", "1", "2", "3", "4"]
    result = parse_row(row)

    assert result.monster == "Dragon"
    assert result.last_day.players_killed == 1
