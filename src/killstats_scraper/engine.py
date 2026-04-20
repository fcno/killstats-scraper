from datetime import UTC, datetime

from playwright.sync_api import sync_playwright

from killstats_scraper.config import CONFIG
from killstats_scraper.models.snapshot import Snapshot, World
from killstats_scraper.parser import parse_row
from killstats_scraper.providers.base import Provider


def run(provider: Provider) -> list[Snapshot]:
    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=CONFIG["user_data_dir"],
            headless=False,
            args=CONFIG["browser_args"],
        )

        page = browser.new_page()
        page.goto(CONFIG["url"])
        page.wait_for_selector(CONFIG["select_selector"])

        worlds = provider.get_worlds(page)

        result: list[Snapshot] = []

        for world_id, world_name in worlds:

            captured_at = datetime.now(UTC).replace(microsecond=0).isoformat()
            snapshot_id = f"{captured_at}_{world_id}"

            provider.select_world(page, world_id)

            rows = provider.get_rows(page)
            parsed_rows = [parse_row(r) for r in rows]

            snapshot = Snapshot(
                snapshot_id=snapshot_id,
                captured_at=captured_at,
                world=World(id=world_id, name=world_name),
                data=parsed_rows,
            )

            result.append(snapshot)

        browser.close()

        return result
