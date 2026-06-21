from app.scraper import fetch_page
from app.parser import parse
from app.config import load_config
from app.logger import setup_logger


def run_pipeline():
    logger = setup_logger()
    config = load_config()

    results = []

    for page in range(
        config["pages"]["start"],
        config["pages"]["end"] + 1
    ):
        url = config["base_url"].format(page)

        html = fetch_page(
            url,
            retries=config["request"]["retries"],
            timeout=config["request"]["timeout"],
            logger=logger
        )

        if not html:
            continue

        results.extend(parse(html, logger))

    logger.info(f"Pipeline completed with {len(results)} items")


if __name__ == "__main__":
    run_pipeline()