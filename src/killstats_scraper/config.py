from typing import Final, TypedDict


class Config(TypedDict):
    url: str
    select_selector: str
    table_row_selector: str
    user_data_dir: str
    browser_args: list[str]


CONFIG: Config = {
    "url": "https://rubinot.com.br/killstats",
    "select_selector": "select",
    "table_row_selector": "table tbody tr",
    "user_data_dir": r"C:\playwright-profile",
    "browser_args": [
        "--start-maximized",
        "--disable-blink-features=AutomationControlled",
    ],
}

THOUSAND_SEPARATOR: Final[str] = "."
