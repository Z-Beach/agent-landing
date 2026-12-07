"""Public, review-gated sponsored offer feed. No visitor tracking is performed."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

LANDING_DIR = Path(__file__).resolve().parent / "landing"

def _date(value):
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed if parsed.tzinfo is not None else None
    except (TypeError, ValueError):
        return None

def list_offers(topic="", audience=""):
    path = Path(os.environ.get("AI_SOUP_ARCHIVE_ADS", str(LANDING_DIR / "archive-sponsored.json")))
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"count": 0, "offers": [], "error": "sponsored feed unavailable"}
    now = datetime.now(timezone.utc)
    offers = []
    for offer in payload.get("offers", []):
        if offer.get("status") != "approved" or offer.get("disclosure") != "Sponsored":
            continue
        url = urlparse(offer.get("destination_url", ""))
        if url.scheme != "https" or not url.netloc:
            continue
        starts = _date(offer.get("starts_at"))
        expires = _date(offer.get("expires_at"))
        if offer.get("starts_at") and starts is None:
            continue
        if offer.get("expires_at") and expires is None:
            continue
        if not all(offer.get(key) for key in ("ad_id", "provider_id", "advertiser", "title", "description", "pricing_model")):
            continue
        if starts and starts > now:
            continue
        if expires and expires <= now:
            continue
        audiences = offer.get("audiences", [])
        if audience and audience not in audiences and "both" not in audiences:
            continue
        topics = offer.get("topics", [])
        if topic and topic.casefold() not in " ".join(str(x) for x in topics).casefold():
            continue
        offers.append(offer)
    return {"count": len(offers), "offers": offers}
