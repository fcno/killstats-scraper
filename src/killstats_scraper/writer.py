import json

from killstats_scraper.models.snapshot import Snapshot


def write_json(data: list[Snapshot], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump([d.model_dump() for d in data], f, ensure_ascii=False, indent=2)
