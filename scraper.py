import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
BASE_DOMAIN = "https://books.toscrape.com/"


def fetch_page(page_number: int, retries: int = 3) -> str:
    """
    Fetch HTML content of a given page with retry mechanism.

    Args:
        page_number (int): Page index to scrape
        retries (int): Number of retry attempts

    Returns:
        str: HTML content of page

    Raises:
        Exception: If all retry attempts fail
    """
    url = BASE_URL.format(page_number)

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            response.encoding = "utf-8"
            return response.text

        except requests.exceptions.RequestException as e:
            print(f"[Retry {attempt}/{retries}] Error fetching page {page_number}: {e}")
            time.sleep(2)

    raise Exception(f"Failed to fetch page {page_number} after {retries} retries")


def clean_price(price_text: str) -> float:
    """
    Convert price string to float.

    Example:
        '£51.77' -> 51.77
    """
    return float(
        price_text.encode("ascii", "ignore")
        .decode()
        .replace("£", "")
        .strip()
    )


def parse_books(html: str) -> list:
    """
    Extract book data from HTML.

    Returns:
        list[dict]: list of books with title, price, url
    """
    soup = BeautifulSoup(html, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    results = []

    for book in books:
        try:
            title = book.h3.a["title"]

            price_raw = book.find("p", class_="price_color").text
            price = clean_price(price_raw)

            relative_url = book.h3.a["href"]
            full_url = urljoin(BASE_DOMAIN, relative_url)

            results.append({
                "title": title,
                "price": price,
                "url": full_url
            })

        except Exception as e:
            print(f"[Parse Error] Skipping book: {e}")
            continue

    return results


def save_to_csv(data: list, output_path: str = "data/products.csv") -> None:
    """
    Save scraped data into CSV file.
    """
    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)


def main():
    """
    Main execution pipeline:
    - iterate pages
    - fetch HTML
    - parse data
    - store results
    """
    all_books = []

    for page in range(1, 3):
        try:
            html = fetch_page(page)
            books = parse_books(html)
            all_books.extend(books)

        except Exception as e:
            print(f"[Page Error] Page {page}: {e}")

    save_to_csv(all_books)

    print("Scraping completed successfully. Data saved to data/products.csv")


if __name__ == "__main__":
    main()