import io
import json
import unittest
from contextlib import redirect_stdout

from HYAI.tools.llm_pricing.cli import main


class CliTest(unittest.TestCase):
    def test_catalog_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(['catalog', '--provider', 'opencode', '--format', 'json'])
        self.assertEqual(rc, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual(data['provider'], 'opencode')
        self.assertIn('plans', data)

    def test_estimate_markdown(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(['estimate', '--provider', 'opencode', '--model', 'missing-model', '--format', 'markdown'])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn('LLM pricing estimate', out)
        self.assertIn('unknown', out.lower())


if __name__ == '__main__':
    unittest.main()
