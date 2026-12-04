import unittest

from HYAI.tools.llm_pricing.core.fx import StaticFxRateProvider, normalize_money_usd
from HYAI.tools.llm_pricing.core.normalize import select_token_prices
from HYAI.tools.llm_pricing.core.schema import ModelRateCard, Money


class NormalizeTest(unittest.TestCase):
    def test_usd_normalization_additive(self):
        m = Money(amount=10.0, currency='EUR', unit='usd_per_month')
        fx = StaticFxRateProvider({('EUR', 'USD'): 1.1}, source_name='test')
        out = normalize_money_usd(m, fx)
        self.assertEqual(out.amount, 10.0)
        self.assertEqual(out.currency, 'EUR')
        self.assertAlmostEqual(out.usd_normalized, 11.0)
        self.assertEqual(out.fx_source, 'test')

    def test_long_context_tier(self):
        model = ModelRateCard(
            id='m', provider='nanogpt',
            input_price=Money(1.0, 'USD', 'usd_per_million_input_tokens'),
            output_price=Money(2.0, 'USD', 'usd_per_million_output_tokens'),
            long_context_threshold_tokens=1000,
            long_context_input_price=Money(3.0, 'USD', 'usd_per_million_input_tokens'),
            long_context_output_price=Money(4.0, 'USD', 'usd_per_million_output_tokens'),
        )
        inp, out, warnings = select_token_prices(model, 2000)
        self.assertEqual(inp.amount, 3.0)
        self.assertEqual(out.amount, 4.0)
        self.assertEqual(warnings, [])


if __name__ == '__main__':
    unittest.main()
