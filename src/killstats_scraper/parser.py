from killstats_scraper.config import THOUSAND_SEPARATOR
from killstats_scraper.models.snapshot import Metrics, Row


def parse_int(value: str) -> int:
    clean = value.replace(THOUSAND_SEPARATOR, "").strip()

    if not clean.isdigit():
        raise RuntimeError(f"Invalid integer value: {value}")

    return int(clean)


def parse_row(values: list[str]) -> Row:
    if len(values) != 5:
        raise RuntimeError(f"Invalid row length: {len(values)}")

    return Row(
        monster=values[0].strip(),
        last_day=Metrics(
            players_killed=parse_int(values[1]),
            monsters_killed=parse_int(values[2]),
        ),
        last_7_days=Metrics(
            players_killed=parse_int(values[3]),
            monsters_killed=parse_int(values[4]),
        ),
    )
