import re
from urllib.parse import urlparse


AMAZON_DOMAINS = {
    "amazon.in",
    "amazon.com",
    "amazon.co.uk",
    "amazon.ca",
    "amazon.de"
}


def extract_asin(product_url):
    """Extract an Amazon ASIN from a supported product URL."""

    hostname = urlparse(product_url).hostname

    if not hostname:
        raise ValueError("Invalid Amazon URL.")

    hostname = hostname.lower().rstrip(".")

    if not any(
        hostname == domain or hostname.endswith("." + domain)
        for domain in AMAZON_DOMAINS
    ):
        raise ValueError("This is not a recognised Amazon domain.")

    match = re.search(
        r"/(?:dp|gp/product)/([A-Z0-9]{10})",
        urlparse(product_url).path,
        re.IGNORECASE
    )

    if not match:
        return None

    return match.group(1).upper()


def get_amazon_connector_status(product_url):
    """Describe the Amazon integration status."""

    asin = extract_asin(product_url)

    return {
        "platform": "Amazon",
        "product_id": asin,
        "connector": "Amazon connector",
        "live_collection_available": False,
        "message": (
            "Amazon product recognised. No authorised live "
            "individual-review provider is configured."
        )
    }