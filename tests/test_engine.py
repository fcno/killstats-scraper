from unittest.mock import MagicMock, patch

from killstats_scraper.engine import run


@patch("killstats_scraper.engine.sync_playwright")
def test_engine(mock_pw) -> None:
    page = MagicMock()

    page.query_selector_all.return_value = [
        MagicMock(get_attribute=lambda x: "1", inner_text=lambda: "World")
    ]

    page.evaluate.return_value = [["Dragon", "1", "2", "3", "4"]]

    browser = MagicMock()
    browser.new_page.return_value = page

    playwright = MagicMock()
    playwright.chromium.launch_persistent_context.return_value = browser

    mock_pw.return_value.__enter__.return_value = playwright

    provider = MagicMock()
    provider.get_worlds.return_value = [("1", "World")]
    provider.get_rows.return_value = [["Dragon", "1", "2", "3", "4"]]

    result = run(provider)

    assert len(result) == 1
