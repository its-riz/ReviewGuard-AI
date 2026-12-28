from urllib.parse import urlparse, parse_qs


def extract_flipkart_product_id(product_url):
    """Extract the Flipkart PID query parameter when available."""

    parsed = urlparse(product_url)
    hostname = parsed.hostname

    if not hostname:
        raise ValueError("Invalid Flipkart URL.")

    hostname = hostname.lower().rstrip(".")

    if not (
        hostname == "flipkart.com"
        or hostname.endswith(".flipkart.com")
    ):
        raise ValueError("This is not a recognised Flipkart domain.")

    params = parse_qs(parsed.query)

    product_ids = params.get("pid", [])

    return product_ids[0] if product_ids else None


def get_flipkart_connector_status(product_url):
    """Describe the Flipkart integration status."""

    product_id = extract_flipkart_product_id(product_url)

    return {
        "platform": "Flipkart",
        "product_id": product_id,
        "connector": "Flipkart connector",
        "live_collection_available": False,
        "message": (
            "Flipkart product URL recognised. No authorised live "
            "individual-review provider is configured."
        )
    }