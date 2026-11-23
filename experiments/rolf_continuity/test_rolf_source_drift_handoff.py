import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

P = Path(__file__).with_name('rolf_source_drift_handoff.py')
spec = importlib.util.spec_from_file_location('source_review', P)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class SourceReviewTests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        (self.root/'transport/memory').mkdir(parents=True)
        (self.root/'A.md').write_text('v1',encoding='utf-8')
        self.expected = m.digest(b'v1')
        manifest = {'topics': [
            {'id':'education','sources':[
                {'path':'A.md','sha256':self.expected}]},
            {'id':'operations','sources':[
                {'path':'A.md','sha256':self.expected}]},
        ]}
        self.manifest = self.root/m.MANIFEST
        self.manifest.write_text(json.dumps(manifest))
    def test_no_drift(self):
        self.assertEqual(m.collect(self.root)['drifts'], [])
    def test_drift_deduplicated_across_topics(self):
        (self.root/'A.md').write_text('v2')
        d = m.collect(self.root)
        self.assertEqual(len(d['drifts']),1)
        self.assertEqual(d['drifts'][0]['topic_ids'],['education','operations'])
    def test_independent_validation_without_promoting(self):
        (self.root/'A.md').write_text('v2')
        packet = m.record(self.root)
        result = m.verify(self.root, packet)
        self.assertEqual(result['source_count'],1)
        self.assertFalse(result['legacy_manifest_updated'])
        self.assertFalse(result['chatgpt_activation_verified'])
        self.assertFalse(result['peer_acknowledged'])
    def test_tampered_packet_is_rejected(self):
        (self.root/'A.md').write_text('v2')
        packet = m.record(self.root)
        packet['next_action'] = 'activate all models'
        with self.assertRaisesRegex(ValueError,'modified'):
            m.verify(self.root,packet)
    def test_source_changes_after_packet(self):
        (self.root/'A.md').write_text('v2')
        packet = m.record(self.root)
        (self.root/'A.md').write_text('v3')
        with self.assertRaisesRegex(ValueError,'source or source manifest changed'):
            m.verify(self.root,packet)
    def test_manifest_changes_after_packet(self):
        packet = m.record(self.root)
        self.manifest.write_text(self.manifest.read_text()+' ')
        with self.assertRaisesRegex(ValueError,'source or source manifest changed'):
            m.verify(self.root,packet)
    def test_parent_traversal_denied(self):
        obj=json.loads(self.manifest.read_text())
        obj['topics'][0]['sources'][0]['path']='../../etc/passwd'
        self.manifest.write_text(json.dumps(obj))
        with self.assertRaisesRegex(ValueError,'unsafe source path'):
            m.collect(self.root)
    def test_symlink_denied(self):
        (self.root/'link.md').symlink_to(self.root/'A.md')
        obj=json.loads(self.manifest.read_text())
        obj['topics'][0]['sources'][0]['path']='link.md'
        self.manifest.write_text(json.dumps(obj))
        with self.assertRaisesRegex(ValueError,'linked'):
            m.collect(self.root)
    def test_cannot_overwrite_record(self):
        p=self.root/'packet.json'
        m.write_exclusive(p,{'a':1})
        with self.assertRaises(FileExistsError):
            m.write_exclusive(p,{'a':2})
        self.assertEqual(json.loads(p.read_text()),{'a':1})


if __name__=='__main__':
    unittest.main()
