import unittest

from HYAI.tools.llm_pricing.adapters.base import AuthContext
from HYAI.tools.llm_pricing.adapters.commandcode import CommandCodeAdapter
from HYAI.tools.llm_pricing.adapters.nanogpt import NanoGPTAdapter
from HYAI.tools.llm_pricing.adapters.opencode import OpenCodeAdapter


class AdaptersTest(unittest.TestCase):
    def test_public_catalogs_have_provider_and_sources(self):
        for cls in (OpenCodeAdapter, CommandCodeAdapter, NanoGPTAdapter):
            snap = cls().fetch_public_catalog()
            self.assertEqual(snap.provider, cls.provider)
            self.assertTrue(snap.sources)
            self.assertTrue(snap.plans)

    def test_account_snapshot_requires_auth(self):
        for cls in (OpenCodeAdapter, CommandCodeAdapter, NanoGPTAdapter):
            acc = cls().fetch_account_snapshot(AuthContext())
            self.assertIn('auth_required', acc.warnings + acc.unknown_reasons)


if __name__ == '__main__':
    unittest.main()
