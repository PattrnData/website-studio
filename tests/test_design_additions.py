"""Offline source/schema/routing regressions; provider responses are labelled fixtures."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('design_upstreams', ROOT/'plugins/website-studio/scripts/website_upstreams.py')
assert spec is not None and spec.loader is not None
u = importlib.util.module_from_spec(spec)
spec.loader.exec_module(u)
NEW = {'LottieFiles/motion-design-skill', 'vercel-labs/web-interface-guidelines',
       'motiondivision/motion', 'CloudAI-X/threejs-skills'}
TASTE = 'leonxlnx/taste-skill'
OLD_TASTE = ['README.md', 'LICENSE', 'skills/taste-skill/SKILL.md']


class DesignAdditionsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR'))
        self.addCleanup(self.tmp.cleanup)
        self.store = Path(self.tmp.name)/'upstream'

    def stage(self):
        def fetch(url):
            if '/commits?' in url:
                return json.dumps([{'sha': 'a'*40}]).encode()
            return ('OFFLINE FIXTURE: '+url).encode()
        with patch.object(u, 'fetch', side_effect=fetch):
            return u.stage(self.store)['snapshot']

    def rewrite(self, snapshot, data):
        raw = u.encode(data)
        old = self.store/'snapshots'/snapshot
        new = old.with_name(u.digest(raw))
        old.rename(new)
        (new/'manifest.json').write_bytes(raw)
        return new.name

    def historical(self, schema):
        sid = self.stage()
        data = u.validate(self.store, sid)
        data['schema'] = schema
        keep = set(u.LEGACY_REPOS) | ({'emilkowalski/skills'} if schema == 2 else set())
        data['sources'] = [s for s in data['sources'] if s['repo'] in keep]
        taste = next(s for s in data['sources'] if s['repo'] == TASTE)
        taste['files'] = [f for f in taste['files'] if f['path'] in OLD_TASTE]
        return self.rewrite(sid, data)

    def test_exact_ten_repositories_no_broad_catalogue(self):
        self.assertEqual(set(u.SOURCES), set(u.LEGACY_REPOS) | {'emilkowalski/skills'} | NEW)
        self.assertNotIn('nexu-io/open-design', u.SOURCES)
        self.assertNotIn('motiondivision/ai-kit', u.SOURCES)  # no licence grant found; reference only

    def test_new_stage_uses_schema_three(self):
        data = u.validate(self.store, self.stage())
        self.assertEqual(data['schema'], 3)
        self.assertEqual(len(data['sources']), 10)

    def test_selected_taste_material_preserves_legacy_file_contract(self):
        schemas = getattr(u, 'SCHEMA_SOURCES', {})
        self.assertEqual(schemas.get(2, {}).get(TASTE), OLD_TASTE)
        for name in ['image-direction', 'brand-mark', 'type']:
            self.assertIn('skills/taste-skill/subskills/'+name+'/SKILL.md', u.SOURCES[TASTE])

    def test_historical_schema_one_and_two_remain_activatable(self):
        for schema, count in [(1, 5), (2, 6)]:
            with self.subTest(schema=schema):
                sid = self.historical(schema)
                self.assertEqual(len(u.validate(self.store, sid)['sources']), count)
                u.activate(self.store, sid)
                new = self.stage()
                u.activate(self.store, new)
                u.activate(self.store, sid)
                self.assertEqual(u.pointer(self.store)['active'], sid)

    def test_new_sources_missing_from_schema_three_rejected(self):
        sid = self.stage()
        data = u.validate(self.store, sid)
        data['schema'] = 3
        data['sources'] = [s for s in data['sources'] if s['repo'] != 'motiondivision/motion']
        sid = self.rewrite(sid, data)
        with self.assertRaises(ValueError):
            u.validate(self.store, sid)

    def test_historical_schema_cannot_smuggle_new_taste_files(self):
        sid = self.historical(2)
        data = u.validate(self.store, sid)
        next(s for s in data['sources'] if s['repo'] == TASTE)['files'].append({'path': 'skills/taste-skill/subskills/type/SKILL.md'})
        sid = self.rewrite(sid, data)
        with self.assertRaises(ValueError):
            u.validate(self.store, sid)

    def test_new_source_fetch_is_exact_file_and_commit_scoped(self):
        self.assertTrue(NEW.issubset(u.SOURCES))
        for repo in NEW:
            for file in u.SOURCES[repo]:
                self.assertTrue(u.allowed_url(f'https://raw.githubusercontent.com/{repo}/'+('a'*40)+'/'+file))
            for suffix in ['main/README.md', ('a'*40)+'/install.sh', ('a'*40)+'/../../etc/passwd']:
                self.assertFalse(u.allowed_url('https://raw.githubusercontent.com/'+repo+'/'+suffix))

    def test_coordinator_retrieval_and_optional_boundaries(self):
        main = ROOT/'plugins/website-studio/skills/website-studio/SKILL.md'
        text = main.read_text()
        self.assertIn('references/design-additions.md', text)
        reference = main.parent/'references/design-additions.md'
        self.assertTrue(reference.is_file())
        content = reference.read_text()
        for name in ['LottieFiles/motion-design-skill', 'vercel-labs/web-interface-guidelines',
                     'CloudAI-X/threejs-skills', 'motiondivision/motion', 'image-direction', 'brand-mark']:
            self.assertIn(name, content)
        for boundary in ['opt-in', 'reduced-motion', 'not connected', 'licence', 'do not install']:
            self.assertIn(boundary, content)


if __name__ == '__main__':
    unittest.main()
