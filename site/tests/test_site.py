"""Tests of the docs checks and of the site build. Run them from the top of the repo:

  python3 -m unittest discover -s site/tests
"""
import os
import re
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build  # noqa: E402
import check  # noqa: E402
import ids  # noqa: E402
import words  # noqa: E402


class DocsFolder(unittest.TestCase):
    """A small docs folder on disk that each test fills."""

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = os.path.join(self.folder.name, 'docs')
        os.makedirs(self.root)
        for module in (check, build):
            old = module.DOCS
            module.DOCS = self.root
            self.addCleanup(setattr, module, 'DOCS', old)

    def write(self, path, text):
        full = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w', encoding='utf8') as file:
            file.write(text)


class Checks(DocsFolder):
    REQUIREMENTS = '# Build tests\n\n::: basics\nBuild.\n\n::: details design\n- REQ-3.1.1.1: Drag Blocks\n:::\n'

    def test_docs_with_no_problem(self):
        self.write('requirements/01-build.md', self.REQUIREMENTS)
        self.write('guide/01-canvas.md', '# Canvas\n\n::: basics\nDrag.\n\n::: details\nDrag it.\n\n::: design\n'
                                         '**REQ-3.1.1.1** Drag Blocks\n\n| ID | Decision |\n|---|---|\n| CANVAS-1 | One |\n:::\n')
        self.assertEqual(check.problems(), [])

    def test_an_id_with_two_definitions(self):
        self.write('guide/01-a.md', '# A\n\n::: design\n| CANVAS-1 | One |\n:::\n')
        self.write('guide/02-b.md', '# B\n\n::: design\n| CANVAS-1 | Two |\n:::\n')
        self.assertEqual(check.problems(), ['docs/guide/02-b.md:4: Defined twice: CANVAS-1, first in docs/guide/01-a.md:4'])

    def test_an_id_with_no_definition(self):
        self.write('guide/01-a.md', '# A\n\n::: design\nAs REQ-9.9.9 and CANVAS-7 say.\n\n| CANVAS-1 | One |\n:::\n')
        self.assertEqual(check.problems(), ['docs/guide/01-a.md:4: Not defined: REQ-9.9.9',
                                            'docs/guide/01-a.md:4: Not defined: CANVAS-7'])

    def test_names_of_standards_and_code_are_no_ids(self):
        self.write('guide/01-a.md', '# A\n\nUTF-8, SHA-256 and `CANVAS-7`.\n\n```\nREQ-1.2.3\n```\n')
        self.assertEqual(check.problems(), [])

    def test_a_section_that_lacks_a_level(self):
        self.write('guide/01-a.md', '# A\n\n## Run\n\n::: basics\nRun it.\n\n::: design\nIt runs.\n:::\n')
        self.assertEqual(check.problems(), ["docs/guide/01-a.md: 'Run': Level left out: Details"])

    def test_an_id_above_design(self):
        self.write('guide/01-a.md', '# A\n\n::: details\nAs CANVAS-1 says.\n\n::: design\n| CANVAS-1 | One |\n:::\n')
        self.assertEqual(check.problems(), ['docs/guide/01-a.md:4: ID above Design: CANVAS-1'])

    def test_a_long_dash(self):
        self.write('guide/01-a.md', '# A\n\nOne \u2014 two.\n')
        self.assertEqual(check.problems(), ['docs/guide/01-a.md:3: Long dash'])

    def test_a_picture_that_the_site_does_not_show(self):
        self.write('guide/01-a.md', '# A\n\n![The canvas](https://example.com/a.png)\n\n<img src="https://example.com/b.png" alt="B">\n')
        self.assertEqual(check.problems(), ['docs/guide/01-a.md:3: Picture from another site: https://example.com/a.png',
                                            'docs/guide/01-a.md:5: Picture from another site: https://example.com/b.png'])

    def test_a_picture_with_no_words(self):
        self.write('guide/01-a.md', '# A\n\n![](https://waveapp.dev/media/a.webp)\n\n<img src="https://waveapp.dev/media/b.webp">\n')
        self.assertEqual(check.problems(), ['docs/guide/01-a.md:3: Picture with no words: https://waveapp.dev/media/a.webp',
                                            'docs/guide/01-a.md:5: Picture with no words: https://waveapp.dev/media/b.webp'])

    def test_a_picture_of_the_website(self):
        self.write('guide/01-a.md', '# A\n\n![The canvas](https://waveapp.dev/media/a.webp)\n\n<img src="https://waveapp.dev/media/b.webp" alt="B" width="480">\n')
        self.assertEqual(check.problems(), [])


class Changed(unittest.TestCase):
    PAGE = '# Halt\n\n## Stop the run\n\n::: details\nIt stops.\n\n::: design\n{}\n:::\n'

    def test_a_section_whose_design_alone_changed(self):
        before, after = {'a.md': self.PAGE.format('Old.')}, {'a.md': self.PAGE.format('New.')}
        self.assertEqual(check.stale_levels(before, after), [('a.md', 'Stop the run')])

    def test_a_section_that_changed_at_details_too(self):
        before = {'a.md': self.PAGE.format('Old.')}
        after = {'a.md': self.PAGE.format('New.').replace('It stops.', 'It stops at once.')}
        self.assertEqual(check.stale_levels(before, after), [])

    def test_the_sections_that_link_to_a_changed_one(self):
        pages = {'guide/a.md': '# A\n\n## Stop the run (now)\n\nText.\n',
                 'guide/b.md': '# B\n\n## Loops\n\nSee [Halt](a.md#stop-the-run-now).\n',
                 'blocks/c.md': '# C\n\nSee [Halt](../guide/a.md#details/stop-the-run-now) and [A](../guide/a.md).\n'}
        self.assertEqual(check.links_to(pages, {('guide/a.md', 'Stop the run (now)')}),
                         ['docs/blocks/c.md: the top of the page', "docs/guide/b.md: 'Loops'"])


class Words(unittest.TestCase):
    def found(self, text):
        return words.look('a.md', f'# A\n\n::: details\n{text}\n\n::: design\nThe modal persists the node, which we simply render.\n:::\n')

    def test_a_plain_text(self):
        self.assertEqual(self.found("Click 'Save my edits' to keep the Block. `we` is code."), [])

    def test_a_long_sentence(self):
        self.assertEqual(self.found('One ' * 29 + 'two.'), ['docs/a.md:4: a sentence of 30 words: One One One One One One One One ...'])

    def test_words_that_do_not_fit(self):
        self.assertEqual(self.found('We simply open the modal of the block.'),
                         ["docs/a.md:4: 'We': call the reader 'you'", "docs/a.md:4: 'simply': say it without this word",
                          "docs/a.md:4: 'modal': write 'window'", "docs/a.md:4: 'block': write 'Block'"])


class RepoOnly(unittest.TestCase):
    def test_a_marked_line_goes(self):
        self.assertEqual(build.without_repo_only('- one\n- two <!-- repo-only -->\n- three'), '- one\n- three')

    def test_a_marked_heading_takes_its_section_along(self):
        text = '# A\n\n## Later <!-- repo-only -->\n\n::: design\nText.\n\n### More\n:::\n\n## Next\n\nText.'
        self.assertEqual(build.without_repo_only(text), '# A\n\n::: design\n:::\n## Next\n\nText.')


class Links(unittest.TestCase):
    DEFINED = {'REQ-3.1.1.1': [('requirements/01-build.md', 5)], 'CANVAS-1': [('guide/05-workbench/02-canvas.md', 9)]}

    def link(self, path, line):
        return build.link_ids(path, line, self.DEFINED)

    def test_an_id_of_another_page(self):
        self.assertEqual(self.link('guide/05-workbench/02-canvas.md', 'As REQ-3.1.1.1 says.'),
                         'As [REQ-3.1.1.1](../../requirements/01-build.md#REQ-3.1.1.1) says.')

    def test_an_id_of_the_same_page(self):
        self.assertEqual(self.link('guide/05-workbench/02-canvas.md', '(CANVAS-1)'), '([CANVAS-1](#CANVAS-1))')

    def test_the_row_that_defines_an_id(self):
        self.assertEqual(self.link('guide/05-workbench/02-canvas.md', '| CANVAS-1 | See REQ-3.1.1.1 |'),
                         '| <span id="CANVAS-1">CANVAS-1</span> | See '
                         '[REQ-3.1.1.1](../../requirements/01-build.md#REQ-3.1.1.1) |')

    def test_the_line_that_defines_a_requirement(self):
        self.assertEqual(self.link('requirements/01-build.md', '- REQ-3.1.1.1: Drag Blocks'),
                         '- <span id="REQ-3.1.1.1">REQ-3.1.1.1</span>: Drag Blocks')

    def test_code_links_headings_and_parts_of_ids_stay(self):
        for line in ('`REQ-3.1.1.1`', '[REQ-3.1.1.1](x.md)', '## REQ-3.1.1.1 Drag', 'REQ-3.1.1.1.2', 'REQ-3.1.1.1-9', 'CANVAS-12'):
            self.assertEqual(self.link('guide/01-a.md', line), line)


class Heads(unittest.TestCase):
    PAGE = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<script>one()</script>\n'
            '<script id="nd-data" type="application/json">{}</script>\n<script src="app.js" defer></script></head></html>')

    def test_the_policy_holds_the_hash_of_each_script_of_the_page(self):
        page = build.with_head(self.PAGE, 'https://waveapp.dev/docs/a.html', 'A', 'About "A"')
        policy = re.search(r'Content-Security-Policy" content="([^"]*)"', page).group(1)
        self.assertEqual(policy.count('sha256-'), 1)
        self.assertLess(page.index('Content-Security-Policy'), page.index('<script>'))

    def test_the_head_names_the_page(self):
        page = build.with_head(self.PAGE, 'https://waveapp.dev/docs/a.html', 'A', 'About "A"')
        self.assertIn('<link rel="canonical" href="https://waveapp.dev/docs/a.html">', page)
        self.assertIn('<meta name="description" content="About &quot;A&quot;">', page)
        self.assertIn('<html lang="en-US">', page)

    def test_the_description_is_the_first_paragraph_of_the_plainest_level(self):
        text = '# A\n\n::: basics\nParallel runs several [parts](b.md) of a Test at the same time.\n\n::: details\nMore of it.\n:::\n'
        self.assertEqual(build.description(text), 'Parallel runs several parts of a Test at the same time.')

    def test_a_long_description_ends_with_a_sentence(self):
        about = build.description(f"# A\n\n{'One sentence of the page. ' * 12}\n")
        self.assertLessEqual(len(about), 200)
        self.assertTrue(about.endswith('.'))

    def test_the_header_of_the_website_stands_above_the_page(self):
        page = build.with_header('<html><head><link rel="stylesheet" href="app.css"></head>\n<body>\n<div id="app"></div></body></html>')
        self.assertLess(page.index('app.css'), page.index('id="site-chrome"'))
        self.assertLess(page.index('id="site-chrome"'), page.index('</head>'))
        self.assertLess(page.index('<header class="snav">'), page.index('<div id="app">'))
        self.assertIn('<a href="/docs/"', page)

    def test_a_page_with_no_place_for_the_header(self):
        with self.assertRaises(build.BuildError):
            build.with_header('<html><body class="x"></body></html>')

    def test_the_address_of_a_page_has_no_order_prefix(self):
        self.assertEqual(build.address_of('blocks/02-controls/07-parallel.md'), 'blocks/controls/parallel.html')
        self.assertEqual(build.address_of('guide/05-workbench/index.md'), 'guide/workbench/index.html')


class Ids(unittest.TestCase):
    def test_what_defines_an_id(self):
        self.assertEqual(ids.defined_on('requirements/01-a.md', '  - REQ-3.1.1.12.1: Loading overlay'), 'REQ-3.1.1.12.1')
        self.assertEqual(ids.defined_on('guide/01-a.md', '| REG-EX-1 | Text |'), 'REG-EX-1')
        self.assertIsNone(ids.defined_on('guide/01-a.md', '- REQ-3.1.1.1: named in a list of the guide'))
        self.assertIsNone(ids.defined_on('guide/01-a.md', '| UTF-8 | Text |'))


if __name__ == '__main__':
    unittest.main()
