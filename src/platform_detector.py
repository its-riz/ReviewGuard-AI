from urllib.parse import urlparse


PLATFORMS = {
    "amazon": [
        "amazon.in",
        "amazon.com",
        "amazon.co.uk",
        "amazon.ca",
        "amazon.de"
    ],
    "flipkart": [
        "flipkart.com"
    ],
    "myntra": [
        "myntra.com"
    ],
    "croma": [
        "croma.com"
    ]
}


def detect_platform(url):
    hostname = urlparse(url).hostname

    if not hostname:
        return "Unknown"

    hostname = hostname.lower().rstrip(".")

    for platform, domains in PLATFORMS.items():
        for domain in domains:

            if hostname == domain or hostname.endswith("." + domain):
                return platform.capitalize()

    return "Unsupported"