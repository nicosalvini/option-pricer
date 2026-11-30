#Options Pricing File 2
import unittest
import option_pricer
import math

#Testing option_pricer
class TestOptionPricer(unittest.TestCase):

    def test_black_scholes_benchmark(self):
        self.inputs = (100, 100, 0.05, 0.2, 1)
        self.call = option_pricer.black_scholes_call_price
        self.put = option_pricer.black_scholes_put_price
        self.assertAlmostEqual(self.call(*self.inputs), 10.45058357, places=7)
        self.assertAlmostEqual(self.put(*self.inputs), 5.57352602, places=7)

    def test_put_call_parity(self):
        self.inputs = (85, 100, 0.03, 0.25, 0.5)
        self.call = option_pricer.black_scholes_call_price
        self.put = option_pricer.black_scholes_put_price
        self.assertAlmostEqual(self.call(*self.inputs) - self.put(*self.inputs), self.inputs[0] - self.inputs[1]*math.exp(-self.inputs[2]*self.inputs[4]))

    def test_black_scholes_at_expiration(self):
        self.assertEqual(option_pricer.black_scholes_call_price(112, 100, 0.05, 0.20, 0), 12)
        self.assertEqual(option_pricer.black_scholes_put_price(112, 100, 0.05, 0.20, 0), 0)
        self.assertEqual(option_pricer.black_scholes_call_price(85, 100, 0.05, 0.20, 0), 0)
        self.assertEqual(option_pricer.black_scholes_put_price(85, 100, 0.05, 0.20, 0), 15)

    def test_black_scholes_at_zero_volitility(self):
        self.assertAlmostEqual(option_pricer.black_scholes_call_price(112, 100, 0.05, 0, 1), 16.87705755, places=7)
        self.assertAlmostEqual(option_pricer.black_scholes_put_price(90, 100, 0.05, 0, 1), 5.12294245, places=7)

    def test_monte_carlo_requires_two_paths(self):
        inputs = (100, 100, 0.05, 0.20, 1)
        pricers = (
            option_pricer.monte_carlo_call_prices,
            option_pricer.monte_carlo_put_prices,
        )

        for pricer in pricers:
            for num_paths in (0, 1):
                with self.subTest(pricer=pricer.__name__, num_paths=num_paths):
                    with self.assertRaisesRegex(ValueError, "at least 2"):
                        pricer(*inputs, num_paths)
