# SPDX-FileCopyrightText: Copyright (c) 2020-2026 Yegor Bugayenko
# SPDX-License-Identifier: MIT

import os
import pathlib
import random
import shutil
import subprocess
import tempfile
import textwrap
import unittest


class UpdateCitationsTest(unittest.TestCase):
    """Behavior of the script that refreshes citation badges."""

    def test_refreshes_count_in_semantic_scholar_badge(self):
        count = random.randint(1, 9999)
        paper = '4ba4a73a4e3030eadb944d4ffbd54c7dbc39a2f8'
        badge = (
            '[![semanticscholar logo](/images/semanticscholar.svg)%d]'
            f'(https://www.semanticscholar.org/paper/{paper}){{:.semanticscholar}}\n'
        )
        with tempfile.TemporaryDirectory() as temp:
            home = pathlib.Path(temp)
            (home / 'scripts').mkdir()
            (home / 'pages').mkdir()
            shutil.copy(pathlib.Path(__file__).with_name('update-citations.sh'), home / 'scripts')
            page = home / 'pages' / '2025.md'
            page.write_text(badge % 0, encoding='utf-8')
            (home / 'requests.py').write_text(
                textwrap.dedent(f'''
                    from types import SimpleNamespace
                    exceptions = SimpleNamespace(RequestException=OSError)
                    class Session:
                        headers = {{}}
                        def get(self, url, params, timeout):
                            return SimpleNamespace(
                                status_code=200 if url.endswith('/paper/{paper}') else 404,
                                json=lambda: {{'citationCount': {count}}}
                            )
                '''),
                encoding='utf-8'
            )
            subprocess.run(
                ['bash', home / 'scripts' / 'update-citations.sh'],
                env={**os.environ, 'PYTHONPATH': temp, 'CITE_DELAY': '0'},
                stdout=subprocess.DEVNULL,
                timeout=30,
                check=False
            )
            self.assertEqual(
                badge % count,
                page.read_text(encoding='utf-8'),
                'The badge was not refreshed with the new count'
            )


if __name__ == '__main__':
    unittest.main()
