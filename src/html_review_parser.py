import json
from bs4 import BeautifulSoup


def find_reviews_in_json(data):
    """Find review objects inside Schema.org JSON-LD data."""

    found = []

    if isinstance(data, list):
        for item in data:
            found.extend(find_reviews_in_json(item))

    elif isinstance(data, dict):
        review_data = data.get("review")

        if review_data:
            if isinstance(review_data, list):
                found.extend(review_data)
            else:
                found.append(review_data)

        # Also inspect nested structures such as @graph.
        for key, value in data.items():
            if key != "review" and isinstance(value, (dict, list)):
                found.extend(find_reviews_in_json(value))

    return found


def normalise_review(review):
    """Convert a structured review into our standard format."""

    if not isinstance(review, dict):
        return None

    text = review.get("reviewBody", "")
    title = review.get("name", "")

    rating_data = review.get("reviewRating", {})
    rating = None

    if isinstance(rating_data, dict):
        rating = rating_data.get("ratingValue")

    author = review.get("author", {})
    if isinstance(author, dict):
        author = author.get("name", "")

    date = review.get("datePublished", "")

    if not text and not title:
        return None

    return {
        "review_text": str(text or title).strip(),
        "review_title": str(title).strip(),
        "review_rating": rating,
        "review_date": date,
        "reviewer_name": str(author).strip(),
        "source": "HTML"
    }


def parse_html_reviews(html):
    """Extract reviews from HTML content we are authorised to process."""

    if not html or not isinstance(html, str):
        raise ValueError("No valid HTML content was provided.")

    soup = BeautifulSoup(html, "html.parser")
    extracted_reviews = []

    # Method 1: Schema.org JSON-LD.
    scripts = soup.find_all(
        "script",
        type="application/ld+json"
    )

    for script in scripts:
        try:
            data = json.loads(script.string or script.get_text())
            reviews = find_reviews_in_json(data)

            for review in reviews:
                normalised = normalise_review(review)

                if normalised:
                    extracted_reviews.append(normalised)

        except (json.JSONDecodeError, TypeError):
            continue

    # Method 2: Common HTML review structures.
    if not extracted_reviews:
        review_blocks = soup.select(
            '[itemprop="review"], .review, .review-item'
        )

        for block in review_blocks:
            body = block.select_one(
                '[itemprop="reviewBody"], '
                '.review-text, .review-content'
            )

            title = block.select_one(
                '[itemprop="name"], .review-title'
            )

            rating_element = block.select_one(
                '[itemprop="ratingValue"], .rating'
            )

            date_element = block.select_one(
                '[itemprop="datePublished"], time'
            )

            author_element = block.select_one(
                '[itemprop="author"], .review-author'
            )

            review_text = (
                body.get_text(" ", strip=True)
                if body else ""
            )

            review_title = (
                title.get_text(" ", strip=True)
                if title else ""
            )

            if not review_text and not review_title:
                continue

            rating = None
            if rating_element:
                rating = (
                    rating_element.get("content")
                    or rating_element.get_text(" ", strip=True)
                )

            review_date = ""
            if date_element:
                review_date = (
                    date_element.get("content")
                    or date_element.get("datetime")
                    or date_element.get_text(" ", strip=True)
                )

            reviewer = (
                author_element.get_text(" ", strip=True)
                if author_element else ""
            )

            extracted_reviews.append({
                "review_text": review_text or review_title,
                "review_title": review_title,
                "review_rating": rating,
                "review_date": review_date,
                "reviewer_name": reviewer,
                "source": "HTML"
            })

    if not extracted_reviews:
        raise ValueError(
            "No supported review structures were found in this HTML. "
            "The page may use JavaScript rendering or an unsupported format."
        )

    return extracted_reviews