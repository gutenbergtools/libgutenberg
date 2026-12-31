import unittest

from libgutenberg.DublinCore import DublinCore
from libgutenberg.GutenbergGlobals import language_map


class TestLanguageMap(unittest.TestCase):
    def test_script_subtags(self):
        for code, name in (
            ('sa-Latn', 'Sanskrit'),
            ('zh-Hans', 'Chinese'),
            ('zh-Hant', 'Chinese'),
            ('sr-cyrl', 'Serbian'),
            ('akk-Xsux', 'Akkadian'),
        ):
            with self.subTest(code=code):
                self.assertEqual(language_map.get(code), name)

    def test_invalid_subtags(self):
        for code in ('xx-Latn', 'sa-Fake', 'zh-', '-Hant', 'zh--Hans'):
            with self.subTest(code=code):
                self.assertIsNone(language_map.get(code, default=None))

    def test_metadata_keeps_script(self):
        dc = DublinCore()
        dc.add_lang_id('zh-Hant')
        self.assertEqual(dc.languages[0].language, 'Chinese')
        self.assertEqual(dc.languages[0].id, 'zh-Hant')
