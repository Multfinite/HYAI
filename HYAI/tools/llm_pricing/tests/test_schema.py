import unittest

from HYAI.tools.llm_pricing.core.schema import Money, Quantity, SourceRef


class SchemaTest(unittest.TestCase):
    def test_money_keeps_native_and_optional_usd(self):
        m = Money(amount=10.0, currency='EUR', unit='usd_per_month', source=SourceRef(kind='official_page', url='https://example.com'))
        d = m.to_dict()
        self.assertEqual(d['amount'], 10.0)
        self.assertEqual(d['currency'], 'EUR')
        self.assertNotIn('usd_normalized', d)

    def test_quantity_unknown_is_null(self):
        q = Quantity(value=None, unit='tokens', unknown_reason='missing')
        d = q.to_dict()
        self.assertIsNone(d['value'])
        self.assertEqual(d['unknown_reason'], 'missing')


if __name__ == '__main__':
    unittest.main()
