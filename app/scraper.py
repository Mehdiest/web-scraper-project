import requests


def fetch_page(url, retries, timeout, logger):
    """
    Fetch HTML content with correct encoding handling.
    """

    headers = {"User-Agent": "Mozilla/5.0"}

    for attempt in range(1, retries + 1):
        try:
            logger.info(f"Fetching URL: {url} (Attempt {attempt})")

            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()

            # 🔥 FIX: Force correct encoding
            response.encoding = "utf-8"

            html = response.text

            logger.info(f"Successfully fetched: {url}")
            return html

        except Exception as e:
            logger.warning(f"Fetch failed (attempt {attempt}): {str(e)}")

    logger.error(f"Failed to fetch after {retries} retries: {url}")
    return None