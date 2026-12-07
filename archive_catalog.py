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


def search_catalog(query="", fmt="", subject="", era="", classification="", offset=0, limit=50):
    data = load_catalog()
    terms = [part.casefold() for part in query.split() if part]
    matches = []
    for record in data["records"]:
        if record.get("rights_status") != "public_domain" or record.get("rights_reviewed") is not True:
            continue
        if fmt and record.get("format") != fmt:
            continue
        subjects = record.get("subjects", [])
        tags = record.get("tags", [])
        secondary = record.get("secondary_classifications", [])
        if not isinstance(subjects, list):
            subjects = [str(subjects)]
        if not isinstance(tags, list):
            tags = [str(tags)]
        if not isinstance(secondary, list):
            secondary = [str(secondary)]
        if subject and subject.casefold() not in " ".join(str(x) for x in subjects + tags).casefold():
            continue
        if era and era.casefold() not in (str(record.get("era_code", "")) + " " + str(record.get("era_label", ""))).casefold():
            continue
        if classification and classification.casefold() not in " ".join(
                [str(record.get("classification", ""))] + [str(x) for x in secondary]).casefold():
            continue
        haystack = " ".join(str(record.get(key, "")) for key in
                            ("id", "title", "creator", "date", "description", "language", "collection",
                             "era_code", "era_label", "classification"))
        haystack += " " + " ".join(str(item) for item in subjects + tags + secondary)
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



def search_fulltext(query, limit=20):
    import sqlite3
    if not query or not query.strip():
        return {"available": True, "query": query, "total": 0, "results": []}
    db_path = Path(os.environ.get("AI_SOUP_ARCHIVE_FTS", str(archive_root() / "index" / "archive-fts.sqlite3")))
    if not db_path.is_file():
        return {"available": False, "query": query, "total": 0, "results": [],
                "message": "Full-text index has not been built yet."}
    limit = min(100, max(1, int(limit)))
    # Quote as a phrase so user-supplied FTS operators cannot alter the SQL query.
    match_query = '"' + query.replace('"', '""') + '"'
    try:
        with sqlite3.connect(db_path) as db:
            rows = db.execute(
                "SELECT record_id, chunk_no, snippet(archive_fts, 5, '', '', ' … ', 24), bm25(archive_fts) "
                "FROM archive_fts WHERE archive_fts MATCH ? ORDER BY bm25(archive_fts) LIMIT ?",
                (match_query, limit)
            ).fetchall()
    except sqlite3.OperationalError as exc:
        return {"available": True, "query": query, "total": 0, "results": [],
                "error": "Search query could not be parsed: " + str(exc)}
    results = []
    for record_id, chunk_no, excerpt, score in rows:
        record = get_record(record_id)
        if record:
            results.append({"record": record, "chunk": chunk_no, "snippet": excerpt, "rank": score})
    return {"available": True, "query": query, "total": len(results), "results": results}
