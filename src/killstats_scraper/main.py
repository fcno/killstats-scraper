from killstats_scraper.engine import run
from killstats_scraper.providers.rubinot import RubinotProvider
from killstats_scraper.writer import write_json


def main() -> None:
    data = run(RubinotProvider())
    write_json(data, "killstats.json")


if __name__ == "__main__":
    main()
