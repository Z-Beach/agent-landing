import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / 'tools' / 'build_archive_index.py'
SPEC = importlib.util.spec_from_file_location('build_archive_index', MODULE_PATH)
INDEXER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INDEXER)

class ArchiveIndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / 'files' / 'books').mkdir(parents=True)
        (self.root / 'metadata').mkdir()
        self.document = self.root / 'files' / 'books' / 'sample.txt'
        self.document.write_text('A small public-domain sample.', encoding='utf-8')

    def tearDown(self):
        self.temp.cleanup()

    def write_sidecar(self, name, **overrides):
        data = {
            'id': name, 'title': 'Sample historical document',
            'rights_status': 'public_domain', 'rights_reviewed': True,
            'rights_basis': 'Reviewed example; jurisdiction and publication details documented.',
            'source_url': 'https://example.org/source',
            'file_path': 'books/sample.txt', 'subjects': ['history', 'sample'],
        }
        data.update(overrides)
        (self.root / 'metadata' / (name + '.json')).write_text(json.dumps(data), encoding='utf-8')

    def test_indexes_only_reviewed_public_domain_records(self):
        self.write_sidecar('sample-record', tags=['steam-power', 'transport'], era_code=600, era_label='Industrial age', classification='600.30', secondary_classifications=['600.40'])
        self.write_sidecar('not-reviewed', rights_reviewed=False)
        records, rejected = INDEXER.build(self.root, 'https://archive.example')
        self.assertEqual([record['id'] for record in records], ['sample-record'])
        self.assertEqual(len(rejected), 1)
        self.assertEqual(records[0]['size_bytes'], self.document.stat().st_size)
        self.assertEqual(records[0]['tags'], ['steam-power', 'transport'])
        self.assertEqual(records[0]['era_code'], 600)
        self.assertEqual(records[0]['classification'], '600.30')
        self.assertEqual(records[0]['secondary_classifications'], ['600.40'])
        self.assertEqual(len(records[0]['sha256']), 64)
        self.assertEqual(records[0]['download_url'], 'https://archive.example/api/archive/file/sample-record')

    def test_rejects_path_traversal(self):
        self.write_sidecar('traversal', file_path='../outside.txt')
        records, rejected = INDEXER.build(self.root, '')
        self.assertEqual(records, [])
        self.assertTrue(any('path escapes archive root' in item for item in rejected))

    def test_requires_a_documented_rights_basis(self):
        self.write_sidecar('no-basis', rights_basis='')
        records, rejected = INDEXER.build(self.root, '')
        self.assertEqual(records, [])
        self.assertTrue(rejected)

if __name__ == '__main__':
    unittest.main()
