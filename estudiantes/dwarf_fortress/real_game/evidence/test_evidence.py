import csv
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent


class EvidencePackageTests(unittest.TestCase):
    def test_package_has_provenance_and_separate_trajectories(self):
        rows = [json.loads(line) for line in (ROOT / "observations.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertGreaterEqual(len(rows), 2)
        trajectories = {row["trajectory"] for row in rows}
        self.assertIn("region3", trajectories)
        self.assertIn("test2", trajectories)
        for row in rows:
            self.assertIn("provenance", row)
            self.assertIn("observation", row)

    def test_replay_reports_unavailable_policies(self):
        with (ROOT / "policy_replay.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        policies = {row["policy"] for row in rows}
        self.assertIn("AdaptiveScorePolicyV1", policies)
        self.assertIn("FinalHeuristicV2C", policies)
        self.assertTrue(any("unavailable" in row["status"] for row in rows))


if __name__ == "__main__":
    unittest.main()
