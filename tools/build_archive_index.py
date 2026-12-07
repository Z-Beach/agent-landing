#!/usr/bin/env python3
"""Build a public catalogue from reviewed JSON sidecars.

The tool never decides that a work is public domain. A human-reviewed sidecar
must explicitly say rights_status=public_domain and rights_reviewed=true.
Document and torrent files must resolve beneath the configured archive root.
"""
import argparse
import hashlib
import json
import mimetypes
import os
import re
import time
from pathlib import Path

ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,100}$")
FORMAT_MAP = {
    ".txt": "text", ".md": "text", ".html": "text", ".htm": "text",
    ".pdf": "pdf", ".jpg": "image", ".jpeg": "image", ".png": "image",
    ".tif": "image", ".tiff": "image", ".wav": "audio", ".mp3": "audio",
    ".flac": "audio", ".mp4": "video", ".mkv": "video", ".csv": "dataset",
    ".jsonl": "dataset", ".parquet": "dataset",
}


def inside(root: Path, relative: str) -> Path:
    if not relative or os.path.isabs(relative):
        raise ValueError("file_path must be a non-empty relative path")
    target = (root / relative).resolve()
    root_real = root.resolve()
    if target != root_real and root_real not in target.parents:
        raise ValueError("path escapes archive root")
    if not target.is_file():
        raise ValueError("referenced file does not exist")
    return target


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def human_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{size} B"


def build(root: Path, base_url: str):
    records, rejected = [], []
    seen_ids = set()
    metadata_dir = root / "metadata"
    if not metadata_dir.exists():
        return records, ["No metadata directory found: " + str(metadata_dir)]
    for sidecar in sorted(metadata_dir.rglob("*.json")):
        try:
            data = json.loads(sidecar.read_text(encoding="utf-8"))
            required = ("id", "title", "rights_status", "rights_reviewed",
                        "rights_basis", "source_url", "file_path")
            missing = [key for key in required if not data.get(key)]
            if missing:
                raise ValueError("missing required fields: " + ", ".join(missing))
            if not ID_RE.fullmatch(data["id"]):
                raise ValueError("invalid id")
            if data["rights_status"] != "public_domain" or data["rights_reviewed"] is not True:
                raise ValueError("not explicitly reviewed as public domain")
            file_path = inside(root / "files", data["file_path"])
            size = file_path.stat().st_size
            digest = sha256_file(file_path)
            rel_file = file_path.relative_to((root / "files").resolve()).as_posix()
            record = {
                "id": data["id"], "title": data["title"],
                "creator": data.get("creator", ""), "date": data.get("date", ""),
                "description": data.get("description", ""),
                "subjects": data.get("subjects", []), "tags": data.get("tags", []), "language": data.get("language", ""),
                "era_code": data.get("era_code"), "era_label": data.get("era_label", ""),
                "classification": data.get("classification", ""),
                "secondary_classifications": data.get("secondary_classifications", []),
                "format": data.get("format") or FORMAT_MAP.get(file_path.suffix.lower(), "other"),
                "mime_type": mimetypes.guess_type(file_path.name)[0] or "application/octet-stream",
                "size_bytes": size, "size_human": human_size(size), "sha256": digest,
                "rights_status": "public_domain", "rights_reviewed": True,
                "rights_basis": data["rights_basis"],
                "rights_reviewed_by": data.get("rights_reviewed_by", ""),
                "rights_reviewed_at": data.get("rights_reviewed_at", ""),
                "source_url": data["source_url"], "source_citation": data.get("source_citation", ""),
                "file_path": rel_file,
                "download_url": data.get("download_url") or (base_url.rstrip("/") + "/api/archive/file/" + data["id"] if base_url else ""),
                "torrent_url": "", "magnet_uri": data.get("magnet_uri", ""),
                "collection": data.get("collection", ""),
            }
            torrent_rel = data.get("torrent_file") or (data["file_path"] + ".torrent")
            try:
                torrent_path = inside(root / "files", torrent_rel)
                record["torrent_url"] = base_url.rstrip("/") + "/api/archive/torrent/" + data["id"] if base_url else ""
                record["torrent_file"] = torrent_path.relative_to((root / "files").resolve()).as_posix()
            except (ValueError, OSError):
                pass
            if record["magnet_uri"] and not record["magnet_uri"].startswith("magnet:?"):
                raise ValueError("magnet_uri must begin magnet:?")
            if data["id"] in seen_ids:
                raise ValueError("duplicate archive id")
            seen_ids.add(data["id"])
            records.append(record)
        except Exception as exc:
            rejected.append(f"{sidecar.relative_to(root)}: {exc}")
    records.sort(key=lambda item: (item.get("title", "").casefold(), item["id"]))
    return records, rejected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=os.environ.get("AI_SOUP_ARCHIVE_ROOT", "/srv/ai-soup-archive"),
                        help="archive root containing files/ and metadata/")
    parser.add_argument("--output", default="landing/archive-index.json")
    parser.add_argument("--base-url", default="", help="live site base URL, if known")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    records, rejected = build(root, args.base_url)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": "1.0.0",
        "catalogue_id": "ai-soup-public-domain-history",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "record_count": len(records),
        "rights_policy": "Only explicitly reviewed public-domain records are included.",
        "records": records,
    }
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Indexed {len(records)} reviewed public-domain records -> {output}")
    for warning in rejected:
        print("SKIPPED:", warning)
    if rejected:
        print(f"{len(rejected)} sidecar(s) skipped; inspect the messages above.")


if __name__ == "__main__":
    main()
