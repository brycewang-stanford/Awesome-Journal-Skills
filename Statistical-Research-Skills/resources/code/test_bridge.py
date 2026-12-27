"""Run from this directory with python -m unittest -v test_bridge.py."""

import unittest

from check_bridge import FIELDS, check


def row(*values):
    return dict(zip(FIELDS, ("T1", *values)))


class BridgeTest(unittest.TestCase):
    def test_comparable_growth(self):
        ok, text = check(row("100", "112", "119", "6.25"))
        self.assertTrue(ok)
        self.assertIn("basis=12 change=7 total=19", text)

    def test_old_denominator(self):
        self.assertFalse(check(row("100", "112", "119", "7.00"))[0])

    def test_negative_change(self):
        self.assertTrue(check(row("90", "80", "76", "-5"))[0])

    def test_round_only_at_display(self):
        self.assertTrue(check(row("1", "32", "33", "3.13"))[0])
        self.assertTrue(check(row("1", "32", "31", "-3.13"))[0])

    def test_unusable_base(self):
        for base in ("", "0", "-1", "NaN", "Infinity", "x", "1e100"):
            with self.subTest(base=base), self.assertRaises(ValueError):
                check(row("100", base, "119", "6.25"))

    def test_non_decimal_spelling(self):
        for printed in ("__1", "1e0", "1%", "1_0", "+."):
            with self.subTest(printed=printed), self.assertRaises(ValueError):
                check(row("100", "100", "101", printed))

    def test_exact_decimal_inputs(self):
        self.assertTrue(check(row("0.100", "0.112", "0.119", "6.25"))[0])


if __name__ == "__main__":
    unittest.main()
