from app.logger import setup_logger
from app.database import init_db, insert_book
from app.scraper import fetch_page
from app.parser import parse
from app.config import load_config


def run_smoke_test():
    logger = setup_logger()
    config = load_config()

    logger.info("=== SMOKE TEST STARTED ===")

    # 1. DB test
    conn = init_db(logger)

    # 2. Fetch test (only 1 page)
    url = config["base_url"].format(1)
    html = fetch_page(
        url,
        retries=config["retries"],
        timeout=config["timeout"],
        logger=logger
    )

    if not html:
        logger.error("Fetch failed in smoke test")
        return

    # 3. Parse test
    books = parse(html, logger)

    if not books:
        logger.error("Parse failed in smoke test")
        return

    # 4. DB insert test (only 1 record)
    insert_book(conn, books[0], logger)

    logger.info(f"Smoke test OK - {len(books)} books parsed")
    logger.info("=== SMOKE TEST COMPLETED SUCCESSFULLY ===")


if __name__ == "__main__":
    run_smoke_test()