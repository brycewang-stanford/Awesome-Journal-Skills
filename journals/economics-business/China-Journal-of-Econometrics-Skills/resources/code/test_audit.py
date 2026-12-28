"""Run from this directory with python -B -m unittest -v test_audit."""
import io
import json
import unittest
from contextlib import redirect_stdout, redirect_stderr

from audit import counts, main, vintage


class CountChecks(unittest.TestCase):
    def test_conditioning_matters(self):
        r = counts(1000, 950, 912)
        self.assertEqual(r["coverage_given_valid"], 0.96)
        self.assertEqual(r["covered_per_attempt"], 0.912)
        self.assertEqual(r["failed"], 50)
        self.assertAlmostEqual(r["mcse_given_valid_if_independent"], 0.00635776, places=6)

    def test_zero_valid(self):
        self.assertIsNone(counts(20, 0, 0)["coverage_given_valid"])

    def test_endpoints(self):
        for covered in (0, 10):
            self.assertIsNone(counts(10, 10, covered)["mcse_given_valid_if_independent"])

    def test_invalid(self):
        for case in [(0, 0, 0), (4, 5, 1), (4, 2, 3), (4, 3, -1)]:
            with self.assertRaises(ValueError):
                counts(*case)


class TimingChecks(unittest.TestCase):
    origin = "2025-04-30T09:30:00+08:00"
    first = "2025-04-15T09:00:00+08:00"
    late = "2025-05-08T09:00:00+08:00"

    def test_delayed_revision(self):
        r = vintage(self.origin, self.first, self.late, self.first)
        self.assertEqual(r["after_origin"], ["used_release"])
        self.assertFalse(r["first_release_after_origin"])

    def test_unobserved_label(self):
        self.assertEqual(vintage(self.origin, self.first, self.first, self.late)["after_origin"],
                         ["last_label"])

    def test_tie_across_time_zones(self):
        r = vintage(self.origin, self.first, "2025-04-30T01:30:00Z", self.first)
        self.assertEqual(r["status"], "verify_order")
        self.assertEqual(r["at_origin_verify_order"], ["used_release"])

    def test_clear(self):
        r = vintage(self.origin, self.first, self.first, self.first)
        self.assertEqual(r["status"], "timestamps_consistent")

    def test_impossible_or_ambiguous(self):
        for used in ("2025-04-01T00:00:00Z", "2025-04-15", "2025-04-16T12:00:00"):
            with self.assertRaises(ValueError):
                vintage(self.origin, self.first, used, self.first)


class CliChecks(unittest.TestCase):
    def test_status(self):
        for valid in ("9", "10"):
            with redirect_stdout(io.StringIO()) as out:
                code = main(["counts", "--attempted", "10", "--valid", valid, "--covered", "8"])
            self.assertEqual(code, int(valid == "9"))
            self.assertEqual(json.loads(out.getvalue())["valid"], int(valid))

    def test_error(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as err:
            main(["counts", "--attempted", "10", "--valid", "12", "--covered", "7"])
        self.assertEqual(err.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
