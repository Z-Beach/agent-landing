"""Read-only catalogue and safe file resolution for the public-domain archive."""
import json
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LANDING_DIR = BASE_DIR / "landing"


def archive_root():
    return Path(os.environ.get("AI_SOUP_ARCHIVE_ROOT", "/srv/ai-soup-archive")).resolve()


def load_catalog():
    index_path = Path(os.environ.get("AI_SOUP_ARCHIVE_INDEX", str(LANDING_DIR / "archive-index.json")))
    try:
        data = json.loads(index_path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("records"), list):
            raise ValueError("invalid archive index structure")
        return data
    except (OSError, json.JSONDecodeError, ValueError):
        return {"schema_version": "1.0.0", "catalogue_id": "ai-soup-public-domain-history",
                "record_count": 0, "records": [], "error": "catalogue unavailable"}


def search_catalog(query="", fmt="", subject="", offset=0, limit=50):
    data = load_catalog()
    terms = [part.casefold() for part in query.split() if part]
    matches = []
    for record in data["records"]:
        if record.get("rights_status") != "public_domain" or record.get("rights_reviewed") is not True:
            continue
        if fmt and record.get("format") != fmt:
            continue
        if subject and subject.casefold() not in " ".join(record.get("subjects", [])).casefold():
            continue
        haystack = " ".join(str(record.get(key, "")) for key in
                            ("id", "title", "creator", "date", "description", "language", "collection"))
        haystack += " " + " ".join(record.get("subjects", []))
        folded = haystack.casefold()
        if all(term in folded for term in terms):
            matches.append(record)
    offset = max(0, int(offset))
    limit = min(100, max(1, int(limit)))
    return {"query": query, "total": len(matches), "offset": offset, "limit": limit,
            "results": matches[offset:offset + limit]}


def get_record(record_id):
    for record in load_catalog()["records"]:
        if record.get("id") == record_id and record.get("rights_status") == "public_domain" and record.get("rights_reviewed") is True:
            return record
    return None


def resolve_record_file(record, kind="file"):
    root = archive_root() / "files"
    key = record.get("file_path") if kind == "file" else record.get("torrent_file")
    if not key or os.path.isabs(key):
        return None
    target = (root / key).resolve()
    root_real = root.resolve()
    if target != root_real and root_real not in target.parents:
        return None
    return target if target.is_file() else None
