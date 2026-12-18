"""Exercise the whole review without a network connection or an API key."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

import plan


class TestReview(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cache = Path(tmp.name)
        self.src = plan.script()
        self.doc = copy.deepcopy(self.src)
        for r in self.doc['rows']:
            r.update(text=r['original'], note='')
        self.initial = plan.plan(self.src, self.doc, self.cache)

    def test_editor_snapshot(self):
        page = (plan.HERE / 'Review.html').read_text(encoding='utf-8')
        data = json.loads(page.split('id="source">')[1].split('</script>')[0])
        for i, r in enumerate(data['rows']):
            self.assertEqual(r.pop('cached'), i < 4)
        self.assertEqual(data, self.src)
        self.assertEqual((self.initial['requests'], self.initial['characters']), (140, 6132))
        self.assertEqual([r['id'] for r in self.initial['reused']], ['N001','N002','N003','N004'])
        self.assertTrue(all(1 <= len(b['takes']) <= 4 for b in self.initial['batches']))
        self.assertTrue(all(c['id'].startswith('N') for b in self.initial['batches'] for c in b['takes']))

    def test_selected_intro(self):
        planned = plan.plan(self.src, cache=self.cache)
        self.assertEqual(planned['changed'], ['N001', 'N002'])
        self.assertEqual([r['id'] for r in planned['reused']], ['N003', 'N004'])
        self.assertEqual((planned['requests'], planned['characters']), (142, 6184))
        older = copy.deepcopy(self.doc)
        del older['draft']
        self.assertEqual(plan.load_edits(self.src, older)['N001'], plan.DRAFT['N001'])
        older['rows'][0]['text'] = 'My own wording.'
        self.assertEqual(plan.load_edits(self.src, older)['N001'], 'My own wording.')

    def test_changed_line_only(self):
        for b in self.initial['batches']:
            for r in b['takes']:
                plan.save_take(r['text'], b'fixture', self.cache)
        self.assertEqual(plan.plan(self.src, self.doc, self.cache)['requests'], 0)
        row = next(r for r in self.doc['rows'] if r['id']=='N069')
        row['note'] = 'Shorter pause'
        self.src['rows'][0]['start'] += .05
        self.assertEqual(plan.plan(self.src, self.doc, self.cache)['requests'], 0)
        row['text'] = 'Test only.'
        result = plan.plan(self.src, self.doc, self.cache)
        self.assertEqual(result['requests'], 1)
        self.assertEqual(result['batches'][0]['takes'][0]['id'], 'N069')
        self.assertEqual(result['notes']['N069'], 'Shorter pause')
        self.assertEqual(len(result['reused']), 143)
        row['text'] = row['original']
        self.doc['rows'][2]['text'] = 'New title.'
        self.assertEqual(plan.plan(self.src, self.doc, self.cache)['requests'], 1)

    def test_guardrails(self):
        self.assertNotEqual(plan.take_id('hello'), plan.take_id('hello', dict(plan.PROFILE, voice_id='other')))
        self.assertNotEqual(plan.take_id('hello'), plan.take_id('hello!'))
        key = plan.save_take('fixture', b'abc', self.cache)
        with self.assertRaises(FileExistsError):
            plan.save_take('fixture', b'xyz', self.cache)
        (self.cache / (key + '.mp3')).write_bytes(b'corrupted')
        with self.assertRaises(ValueError):
            plan.cached(key, self.cache)
        for case in ['extra', 'wrong revision', 'radio', 'blank']:
            doc = copy.deepcopy(self.doc)
            if case == 'extra':
                doc['rows'].append(doc['rows'][0])
            elif case == 'wrong revision':
                doc['revision'] = 'stale'
            elif case == 'radio':
                next(r for r in doc['rows'] if r['kind']=='Radio')['text'] = 'new'
            else:
                doc['rows'][0]['text'] = '   '
            with self.assertRaises(ValueError):
                plan.plan(self.src, doc, self.cache)


if __name__ == '__main__':
    unittest.main()
