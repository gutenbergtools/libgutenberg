import unittest
from types import SimpleNamespace

from lxml import etree

from libgutenberg.DublinCore import GutenbergDublinCore


class TestHTMLLanguages(unittest.TestCase):
    def parse(self, attributes, body):
        html = etree.fromstring(
            f'<html xmlns="http://www.w3.org/1999/xhtml" {attributes}>'
            f'<head><title>Book</title></head><body>{body}</body></html>'
        )
        dc = GutenbergDublinCore()
        dc.load_from_parser(SimpleNamespace(xhtml=html))
        return dc

    def test_prose_cannot_replace_document_language(self):
        body = ('Title: Example\n\n'
                'language: one, a small Ukrainian news-sheet doubtless ironically\n\n')
        for attributes in ('lang="en"', 'xml:lang="en"'):
            with self.subTest(attributes=attributes):
                dc = self.parse(attributes, body)
                self.assertEqual([lang.id for lang in dc.languages], ['en'])
                self.assertEqual(dc.title, 'Example')

    def test_header_languages_when_document_language_is_missing(self):
        for attributes in ('', 'lang=""'):
            with self.subTest(attributes=attributes):
                dc = self.parse(attributes, 'Language: English and French\n\n')
                self.assertEqual([lang.id for lang in dc.languages], ['en', 'fr'])
