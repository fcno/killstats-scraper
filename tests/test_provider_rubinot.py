from unittest.mock import MagicMock

from killstats_scraper.providers.rubinot import RubinotProvider


def test_get_worlds() -> None:
    page = MagicMock()

    option = MagicMock()
    option.get_attribute.return_value = "1"
    option.inner_text.return_value = "World"

    page.query_selector_all.return_value = [option]

    provider = RubinotProvider()

    worlds = provider.get_worlds(page)

    assert worlds == [("1", "World")]
