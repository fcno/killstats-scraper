from typing import cast

from playwright.sync_api import Page

from killstats_scraper.config import CONFIG
from killstats_scraper.providers.base import Provider


class RubinotProvider(Provider):

    def get_worlds(self, page: Page) -> list[tuple[str, str]]:
        options = page.query_selector_all(f"{CONFIG['select_selector']} option")

        worlds = []

        for opt in options:
            world_id = opt.get_attribute("value")
            world_name = opt.inner_text().strip()

            if world_id:
                worlds.append((world_id, world_name))

        return worlds

    def select_world(self, page: Page, world_id: str) -> None:
        page.select_option(CONFIG["select_selector"], world_id)

        page.wait_for_function(f"""
        () => document.querySelectorAll("{CONFIG['table_row_selector']}").length > 0
        """)

    def get_rows(self, page: Page) -> list[list[str]]:
        result = page.evaluate(f"""
        () => Array.from(document.querySelectorAll("{CONFIG['table_row_selector']}"))
            .map(tr => Array.from(tr.querySelectorAll("td")).map(td => td.innerText))
        """)

        return cast(list[list[str]], result)
