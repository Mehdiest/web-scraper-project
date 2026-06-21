from fastapi import FastAPI
from app.config import load_config
from app.logger import setup_logger
from app.scraper import fetch_page
from app.parser import parse
from app.models import ScrapeResponse

app = FastAPI(title="Scraping Pipeline API")

logger = setup_logger()
config = load_config()


@app.get("/")
def home():
    return {"status": "running", "message": "Scraping API is active"}


@app.get("/scrape", response_model=ScrapeResponse)
def scrape_pages(start: int = 1, end: int = 2):

    results = []

    for page in range(start, end + 1):

        url = config["base_url"].format(page)

        html = fetch_page(
            url,
            retries=config["request"]["retries"],
            timeout=config["request"]["timeout"],
            logger=logger
        )

        if not html:
            continue

        books = parse(html, logger)
        results.extend(books)

    return ScrapeResponse(
        pages=f"{start}-{end}",
        count=len(results),
        data=results
    )