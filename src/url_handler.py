from urllib.parse import urlparse


def validate_url(url):
    if not isinstance(url, str) or not url.strip():
        return False, "Please enter a product URL."

    url = url.strip()

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return False, "URL must begin with http:// or https://."

        if not parsed.hostname:
            return False, "Invalid URL: website domain is missing."

        if parsed.username or parsed.password:
            return False, "URLs containing embedded login credentials are not allowed."

        hostname = parsed.hostname.lower().rstrip(".")

        if hostname in ("localhost",) or hostname.endswith(".localhost"):
            return False, "Localhost URLs are not supported."

        if hostname.startswith("127.") or hostname == "0.0.0.0":
            return False, "Local IP addresses are not supported."

        if "." not in hostname:
            return False, "Please enter a complete website URL."

        return True, "URL format is valid."

    except Exception:
        return False, "Unable to validate this URL."