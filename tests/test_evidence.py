"""Negative controls for the pilot. No network or edits to the actual table."""
import contextlib
import csv
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate


class Evidence(unittest.TestCase):
    def run_case(self, row=0, **changes):
        with validate.CANDIDATES.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        rows[row].update(changes)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "pilot.csv"
            with p.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=validate.EXPECTED_HEADER)
                w.writeheader()
                w.writerows(rows)
            log = io.StringIO()
            with patch.object(validate, "CANDIDATES", p), contextlib.redirect_stdout(log):
                result = validate.main()
            return result, log.getvalue()

    def test_pilot(self):
        self.assertEqual(self.run_case()[0], 0)

    def test_missing_evidence(self):
        self.assertIn("non-exploitation", self.run_case(3, development_status="never_exploited")[1])

    def test_secondary_without_code(self):
        self.assertIn("missing secondary", self.run_case(reason_codes="")[1])

    def test_wrong_quote_citation(self):
        _, log = self.run_case(reason_evidence_tier="primary_documented",
            evidence_availability="primary_examined", extraction_status="extracted",
            source_primary="PMID 12345")
        self.assertIn("quote source", log)
        self.assertIn("README.md must contain", log)
        self.assertIn("registration.md must contain", log)

    def test_no_reason(self):
        self.assertIn("legacy status", self.run_case(reason_codes="NONE")[1])


if __name__ == "__main__":
    unittest.main()
