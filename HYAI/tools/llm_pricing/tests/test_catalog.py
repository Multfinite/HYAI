import unittest

from HYAI.tools.llm_pricing.core.catalog import build_normalized_catalog, catalog_to_yaml
from HYAI.tools.llm_pricing.core.schema import (
    Allowance, ModelRateCard, Money, Plan, ProviderSnapshot, Quantity, SourceRef, utc_now_iso,
)


class CatalogTest(unittest.TestCase):
    def test_normalized_catalog_hierarchy(self):
        snap = ProviderSnapshot(
            provider='opencode', fetched_at=utc_now_iso(),
            sources=[SourceRef(kind='official_docs', url='https://opencode.ai/docs/console/go/')],
            plans=[Plan(id='go', name='Go', provider='opencode', overage_mode='extra_usage_balance', includes_models=['m1'],
                        allowances=[Allowance(id='go-5h', scope='plan', metric='percent_allowance', limit=Quantity(20, 'percent'), period='rolling_5h', reset_rule='rolling')])],
            models=[ModelRateCard(id='m1', provider='opencode', name='Model 1', context_window=128000,
                                  input_price=Money(1.0, 'USD', 'usd_per_million_input_tokens'), subscription_effect='included', plan_ids=['go'])],
        )
        cat = build_normalized_catalog([snap])
        self.assertIn('models', cat)
        self.assertIn('m1', cat['models'])
        prov = cat['models']['m1']['providers']['opencode.ai']
        self.assertIn('pay-as-you-go', prov)
        self.assertIn('go', prov)
        self.assertEqual(prov['go']['quotas'][0]['id'], 'go-5h')

    def test_catalog_to_yaml(self):
        snap = ProviderSnapshot(provider='nanogpt', fetched_at=utc_now_iso(), plans=[], models=[])
        y = catalog_to_yaml(build_normalized_catalog([snap]))
        self.assertIn('schema: hyai.llm_pricing.catalog/v1', y)
        self.assertIn('models:', y)


if __name__ == '__main__':
    unittest.main()
