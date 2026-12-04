import unittest

from HYAI.tools.llm_pricing.core.analyzer import estimate_model
from HYAI.tools.llm_pricing.core.schema import (
    Allowance, ModelRateCard, Money, Plan, ProviderSnapshot, Quantity, SourceRef, UsageProfile, utc_now_iso,
)


class AnalyzerTest(unittest.TestCase):
    def test_included_model_has_zero_overage(self):
        snap = ProviderSnapshot(
            provider='opencode', fetched_at=utc_now_iso(),
            plans=[Plan(id='p1', name='Go', provider='opencode', includes_models=['m1'], allowances=[
                Allowance(id='a1', scope='plan', metric='input_tokens', limit=Quantity(1_000_000, 'tokens'), remaining=Quantity(1_000_000, 'tokens'), period='rolling_weekly', reset_rule='rolling')
            ])],
            models=[ModelRateCard(id='m1', provider='opencode', input_price=Money(1.0, 'USD', 'usd_per_million_input_tokens'), output_price=Money(2.0, 'USD', 'usd_per_million_output_tokens'), subscription_effect='included', plan_ids=['p1'])],
        )
        est = estimate_model(snap, 'm1', UsageProfile(input_tokens=1000, output_tokens=100), plan_id='p1')
        self.assertEqual(est.subscription_fit, 'fit')
        self.assertEqual(est.overage_cost.amount, 0.0)
        self.assertEqual(est.effective_cost.amount, 0.0)

    def test_unknown_when_no_allowance_data(self):
        snap = ProviderSnapshot(
            provider='opencode', fetched_at=utc_now_iso(),
            plans=[Plan(id='p1', name='Go', provider='opencode', includes_models=['m1'])],
            models=[ModelRateCard(id='m1', provider='opencode', input_price=Money(1.0, 'USD', 'usd_per_million_input_tokens'), subscription_effect='included', plan_ids=['p1'])],
        )
        est = estimate_model(snap, 'm1', UsageProfile(input_tokens=1000), plan_id='p1')
        self.assertIn(est.subscription_fit, {'unknown', 'fit', 'partial'})
        self.assertTrue(est.unknown_reasons)


if __name__ == '__main__':
    unittest.main()
