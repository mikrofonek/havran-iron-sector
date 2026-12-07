"""Verify playable entry points, documentation links and release integrity."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
import zipfile

SPEC = importlib.util.spec_from_file_location('package_release', Path(__file__).with_name('package_release.py'))
release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release)
EXISTING_DIST = None


class LinkValidationTests(unittest.TestCase):
    def test_relative_paths_preserve_archive_layout(self):
        self.assertEqual(release.local_target('docs/guide.md', '../game/index.html?v=53#start'), 'game/index.html')
        self.assertEqual(release.local_target('README.md', 'docs/My%20Guide.md'), 'docs/My Guide.md')

    def test_external_links_and_same_page_fragments_need_no_archive_file(self):
        for link in ('https://example.com/guide', '//example.com/guide', 'data:image/png;base64,abc', '#controls'):
            self.assertIsNone(release.local_target('index.html', link))

    def test_missing_html_assets_and_markdown_documents_stop_packaging(self):
        for name, content in [('index.html', b'<script src="missing.js"></script>'),
                              ('index.html', b'<img src="missing.png">'),
                              ('README.md', b'[Guide](missing.md)')]:
            with self.subTest(name=name, content=content):
                with self.assertRaisesRegex(ValueError, 'Broken local link'):
                    release.validate_links({name: content})

    def test_packaged_relative_assets_with_query_and_fragment_are_valid(self):
        release.validate_links({'game/index.html': b'<script src="game.js?v=53"></script><a href="#start">Start</a>',
                                'game/game.js': b'', 'README.md': b'[Game](game/index.html#start)'})

    def test_omitted_existing_development_file_links_to_public_source(self):
        files = {'README.md': b'[QA](havran-tests-5-3/QA-5-3.md#mereni)'}
        rewritten = release.online_development_links(files)
        self.assertIn(b'/blob/main/havran-tests-5-3/QA-5-3.md#mereni', rewritten['README.md'])
        release.validate_links(rewritten)

    def test_unknown_development_target_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unknown documentation target'):
            release.online_development_links({'README.md': b'[Missing](does-not-exist.md)'})


class ReleaseArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = None
        if EXISTING_DIST is None:
            cls.temporary = tempfile.TemporaryDirectory(prefix='havran-packages-')
            cls.directory = Path(cls.temporary.name)
            original = release.OUT
            try:
                release.OUT = cls.directory
                release.main()
            finally:
                release.OUT = original
        else:
            cls.directory = EXISTING_DIST
        cls.packages = {}
        for label in ('classic', 'gpu', 'kampan', 'demo-html5', 'komplet'):
            with zipfile.ZipFile(cls.directory / f'havran-5-3-{label}.zip') as archive:
                if archive.testzip() is not None:
                    raise AssertionError(f'Corrupt archive: {label}')
                cls.packages[label] = {name: archive.read(name) for name in archive.namelist()}

    @classmethod
    def tearDownClass(cls):
        if cls.temporary is not None:
            cls.temporary.cleanup()

    def test_every_download_has_a_root_entry_point(self):
        for label, files in self.packages.items():
            with self.subTest(package=label):
                self.assertIn('index.html', files)

    def test_all_local_documentation_and_html_links_resolve(self):
        for label, files in self.packages.items():
            with self.subTest(package=label):
                release.validate_links(files)

    def test_standalone_launchers_and_bilingual_guides_match_the_edition(self):
        for label, folder in [('classic', 'iron-sector'), ('gpu', 'havran-apple-silicon')]:
            with self.subTest(package=label):
                files = self.packages[label]
                entry = f'{folder}/index.html'.encode()
                self.assertIn(entry, files['index.html'])
                self.assertIn(entry, files['README.md'])
                self.assertIn(entry, files['README.en.md'])
                self.assertIn('offline', files['README.md'].decode())
                self.assertIn('offline', files['README.en.md'].decode())

    def test_campaign_contains_both_editions_and_the_advertised_offline_demo(self):
        files = self.packages['kampan']
        for folder in ('iron-sector', 'havran-apple-silicon', 'havran-5-3-demo'):
            self.assertIn(folder + '/index.html', files)
            self.assertIn(folder + '/game.js', files)

    def test_campaign_qa_links_online_while_complete_download_keeps_sources_local(self):
        self.assertIn(b'https://github.com/mikrofonek/havran-iron-sector/blob/main/havran-tests-5-3/QA-5-3.md',
                      self.packages['kampan']['README.md'])
        complete = self.packages['komplet']
        for name in ('CONTRIBUTING.md', 'havran-tests-5-3/QA-5-3.md',
                     'havran-tests-5-3/run-tests.cjs', 'scripts/package_release.py',
                     'scripts/test_package_release.py', '.github/workflows/publish.yml'):
            self.assertIn(name, complete)
        self.assertIn(b'](havran-tests-5-3/QA-5-3.md)', complete['README.md'])

    def test_downloads_match_the_published_checksums(self):
        checksums = dict(line.split(maxsplit=1)[::-1]
                         for line in (self.directory / 'SHA256SUMS.txt').read_text().splitlines())
        for label in self.packages:
            name = f'havran-5-3-{label}.zip'
            self.assertEqual(hashlib.sha256((self.directory / name).read_bytes()).hexdigest(), checksums[name])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dist', type=Path, help='Check existing packages instead of building temporary ones.')
    args, unittest_args = parser.parse_known_args()
    EXISTING_DIST = args.dist.resolve() if args.dist else None
    unittest.main(argv=[__file__, *unittest_args])
