# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Yegor Bugayenko
# SPDX-License-Identifier: MIT

import pathlib
import shutil
import subprocess
import tempfile
import unittest
import zipfile


class IeeePackageTest(unittest.TestCase):
    """Verify Make tracks both outputs of the packaging step."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = pathlib.Path(self.temp.name)
        source = pathlib.Path(__file__).resolve().parents[1] / 'proceedings'
        for name in ('Makefile', 'make-ieee-package.sh'):
            shutil.copy(source / name, root / name)
        # The dependency under test is packaging, not TeX or PDF processing.
        (root / 'make-ieee-package-list.rb').write_text(
            "File.write('package.txt', 'synthetic package')\n",
            encoding='utf-8'
        )
        self.year = root / '2026'
        self.year.mkdir()
        (self.year / 'Makefile').touch()
        for name in ('book.pdf', 'cover.pdf', 'date.txt', 'location.txt', 'issn.txt', 'isbn.txt'):
            (self.year / name).touch()
        (self.year / 'ieee-record.txt').write_text('12345\n', encoding='utf-8')
        (self.year / 'ieee-part.txt').write_text('TEST-ART\n', encoding='utf-8')
        self.archive = self.year / '12345_TEST-ART.zip'
        self.manifest = self.year / 'ieee-package-list' / 'package.txt'

    def build(self):
        result = subprocess.run(
            ['make', '-j2', '-f', '../Makefile', 'ieee'],
            cwd=self.year, check=True, capture_output=True, text=True, timeout=30
        )
        return result.stdout

    def assert_package(self):
        self.assertTrue(self.archive.is_file())
        self.assertTrue(self.manifest.is_file())
        with zipfile.ZipFile(self.archive) as package:
            self.assertEqual(b'synthetic package', package.read(f'{self.archive.stem}/package.txt'))

    def test_rebuilds_deleted_zip(self):
        self.build()
        self.assert_package()
        self.archive.unlink()
        self.build()
        self.assert_package()

    def test_rebuilds_deleted_manifest(self):
        self.build()
        self.manifest.unlink()
        self.build()
        self.assert_package()

    def test_uses_changed_record_and_part(self):
        self.build()
        (self.year / 'ieee-record.txt').write_text('67890\n', encoding='utf-8')
        (self.year / 'ieee-part.txt').write_text('OTHER-ART\n', encoding='utf-8')
        self.archive = self.year / '67890_OTHER-ART.zip'
        self.build()
        self.assert_package()

    def test_keeps_up_to_date_outputs(self):
        self.build()
        before = self.archive.stat().st_mtime_ns
        self.assertNotIn('../make-ieee-package.sh', self.build())
        self.assertEqual(before, self.archive.stat().st_mtime_ns)


if __name__ == '__main__':
    unittest.main()
