#!/usr/bin/env python3
"""Build a local SQLite FTS5 index for reviewed archive documents.

Text, Markdown, CSV, JSON, and HTML are indexed directly. PDFs are indexed
when pdftotext is installed. Scanned-image OCR is a later opt-in pipeline.
"""
import argparse
import json
import os
import shutil
import sqlite3
import subprocess
from pathlib import Path

TEXT_SUFFIXES = {'.txt', '.md', '.csv', '.json', '.jsonl', '.xml', '.html', '.htm'}
CHUNK_SIZE = 12000
CHUNK_OVERLAP = 500

def safe_file(root, rel):
    if not rel or os.path.isabs(rel):
        raise ValueError('file_path must be relative')
    target = (root / 'files' / rel).resolve()
    base = (root / 'files').resolve()
    if base not in target.parents or not target.is_file():
        raise ValueError('file is missing or escapes archive root')
    return target

def extract_text(path):
    suffix = path.suffix.lower()
    if suffix in TEXT_SUFFIXES:
        return path.read_text(encoding='utf-8', errors='replace')
    if suffix == '.pdf' and shutil.which('pdftotext'):
        result = subprocess.run(['pdftotext', '-layout', str(path), '-'],
                                capture_output=True, text=True, timeout=180, check=True)
        return result.stdout
    return ''

def chunks(text):
    text = text.strip()
    start = 0
    while start < len(text):
        end = min(len(text), start + CHUNK_SIZE)
        yield text[start:end]
        if end == len(text):
            break
        start = max(start + 1, end - CHUNK_OVERLAP)

def build(root, index_path, output):
    catalogue = json.loads(index_path.read_text(encoding='utf-8'))
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        output.unlink()
    db = sqlite3.connect(output)
    db.execute("CREATE VIRTUAL TABLE archive_fts USING fts5(record_id UNINDEXED, chunk_no UNINDEXED, title, creator, subjects, body, tokenize='unicode61')")
    indexed = skipped = 0
    for record in catalogue.get('records', []):
        if record.get('rights_status') != 'public_domain' or record.get('rights_reviewed') is not True:
            continue
        try:
            path = safe_file(root, record.get('file_path', ''))
            text = extract_text(path)
            if not text.strip():
                skipped += 1
                continue
            subject_text = ' '.join(record.get('subjects', []))
            for number, chunk in enumerate(chunks(text)):
                db.execute('INSERT INTO archive_fts(record_id, chunk_no, title, creator, subjects, body) VALUES (?, ?, ?, ?, ?, ?)',
                           (record['id'], number, record.get('title', ''), record.get('creator', ''), subject_text, chunk))
            indexed += 1
        except Exception as exc:
            print('SKIPPED', record.get('id', '<unknown>'), str(exc))
            skipped += 1
    db.commit()
    db.execute('CREATE INDEX IF NOT EXISTS archive_record_id_idx ON archive_fts(record_id)')
    db.close()
    print(f'Indexed text for {indexed} documents; skipped {skipped}; database: {output}')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default=os.environ.get('AI_SOUP_ARCHIVE_ROOT', '/srv/ai-soup-archive'))
    parser.add_argument('--index', default='landing/archive-index.json')
    parser.add_argument('--output', default='')
    args = parser.parse_args()
    root = Path(args.root).resolve()
    output = Path(args.output) if args.output else root / 'index' / 'archive-fts.sqlite3'
    build(root, Path(args.index), output)

if __name__ == '__main__':
    main()
