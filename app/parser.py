def parse(html, logger):
    """
    Parse book data with robust price cleaning.
    """

    if not html:
        logger.error("Empty HTML received for parsing")
        return []

    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")

    books = soup.find_all("article", class_="product_pod")
    results = []

    for idx, book in enumerate(books):
        try:
            title = book.h3.a["title"]

            price_text = book.find("p", class_="price_color").text

            # 🔥 FIX: clean encoding + symbols safely
            price_text = (
                price_text
                .replace("Â", "")
                .replace("£", "")
                .strip()
            )

            price = float(price_text)

            url = book.h3.a["href"]

            results.append({
                "title": title,
                "price": price,
                "url": url
            })

        except Exception as e:
            logger.warning(f"Parse error on item {idx}: {str(e)}")
            continue

    logger.info(f"Parsed {len(results)} items successfully")
    return results