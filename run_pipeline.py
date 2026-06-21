from app.config import load_config
from app.logger import setup_logger
from app.scraper import fetch_page
from app.parser import parse
from app.database import init_db, insert_book


def run():
    config = load_config()
    logger = setup_logger()

    logger.info("=== PIPELINE STARTED ===")

    conn = init_db(logger)

    start = config["pages"]["start"]
    end = config["pages"]["end"]

    for page in range(start, end + 1):

        url = config["base_url"].format(page)

        html = fetch_page(
            url,
            retries=config["request"]["retries"],
            timeout=config["request"]["timeout"],
            logger=logger
        )

        if not html:
            logger.warning(f"Skipping page {page}")
            continue

        books = parse(html, logger)

        for book in books:
            insert_book(conn, book, logger)

    logger.info("=== PIPELINE COMPLETED ===")


if __name__ == "__main__":
    run()