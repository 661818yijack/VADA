"""Offline contract tests for the scouting records and their command line."""
import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from vada import fingerprint, load, review

ROOT = Path(__file__).resolve().parent
EXAMPLES = ROOT / "examples"


class ScoutTests(unittest.TestCase):
    def setUp(self):
        self.brief = load(EXAMPLES / "brief.json")
        self.targets = load(EXAMPLES / "targets.json")
        self.v1 = load(EXAMPLES / "v1.json")
        self.v2 = load(EXAMPLES / "v2.json")

    def check(self, record, **changes):
        return review(self.brief, self.targets, record | changes)

    def reject(self, record, **changes):
        with self.assertRaises(ValueError):
            self.check(record, **changes)

    def test_evidence_not_route_determines_sufficiency(self):
        for route in (self.v1, self.v2):
            for evidence, expected in ((self.v1, "LIMIT_REACHED"), (self.v2, "SUFFICIENT")):
                with self.subTest(route=route["version"], evidence=evidence["version"]):
                    result = self.check(route, answers=evidence["answers"], sources=evidence["sources"])
                    self.assertEqual(result["status"], expected)
                    self.assertEqual(result["gaps"], {"slot": "conflict"} if evidence is self.v1 else {})
                    self.assertEqual(result["retained_claims"], 3 if evidence is self.v1 else 2)

    def test_budget_boundaries(self):
        self.assertEqual(self.check(self.v2, elapsed_seconds=900)["status"], "SUFFICIENT")
        self.assertEqual(self.check(self.v2, elapsed_seconds=901)["status"], "OVER_BUDGET")
        self.assertEqual(self.check(self.v1, elapsed_seconds=900)["status"], "LIMIT_REACHED")
        self.reject(self.v2, cycle=2, prior_seconds=300, elapsed_seconds=800)
        self.brief["max_cycles"] = 2
        digest = fingerprint(self.brief, self.targets)
        for elapsed, expected in ((600, "OPEN_GAPS"), (601, "LIMIT_REACHED")):
            result = self.check(self.v1, input_sha256=digest, elapsed_seconds=elapsed)
            self.assertEqual(result["status"], expected)

    def test_cumulative_time(self):
        self.reject(self.v2, prior_seconds=1)
        self.brief["max_cycles"] = 2
        second = self.v2 | {"cycle": 2, "input_sha256": fingerprint(self.brief, self.targets)}
        self.reject(second, prior_seconds=299, elapsed_seconds=800)
        self.reject(second, prior_seconds=300, elapsed_seconds=480)
        self.reject(second, prior_seconds=500, elapsed_seconds=499)
        self.assertEqual(self.check(second, prior_seconds=300, elapsed_seconds=622)["status"],
                         "SUFFICIENT")

    def test_next_cycle_requires_enough_time_remaining(self):
        self.brief["max_cycles"] = 2
        digest = fingerprint(self.brief, self.targets)
        self.reject(self.v1, input_sha256=digest, cycle=2, prior_seconds=601,
                    completed=[], expansions={}, elapsed_seconds=601)
        result = self.check(self.v1, input_sha256=digest, cycle=2, prior_seconds=600,
                            completed=[], expansions={}, elapsed_seconds=603)
        self.assertEqual(result["status"], "INTERRUPTED")

    def test_short_rounds_never_grant_coverage(self):
        short = [{"seconds": seconds, "covered": list(self.targets)} for seconds in (150, 149)]
        self.reject(self.v1, expansions={"B2": short})
        result = self.check(self.v1, completed=["A1", "B1", "A2"], expansions={"B2": short})
        self.assertEqual(result["status"], "INTERRUPTED")

    def test_frozen_brief_and_independent_inventory(self):
        swapped = {"F1": "slot", "F2": "room"}
        with self.assertRaises(ValueError):
            review(self.brief, swapped, self.v2)
        with self.assertRaises(ValueError):
            fingerprint(self.brief, {"F1": "room"})
        for targets in ({}, self.targets | {"F3": "room"}):
            with self.assertRaises(ValueError):
                review(self.brief, targets, self.v2 | {"input_sha256": fingerprint(self.brief, targets)})
        self.brief["topics"]["slot"]["requires"] = "A different evidence requirement."
        self.reject(self.v2)

    def test_protocol_order_and_interruptions(self):
        self.reject(self.v1, completed=["A1", "A2", "B2", "A3"])
        self.reject(self.v2, completed=["D1", "Yin", "D2", "Yang"])
        self.reject(self.v2, completed=["D1", "Yang", "D2"])
        self.reject(self.v2, completed=[], expansions={"Yang": []})
        self.reject(self.v2, expansions={"Yin": self.v2["expansions"]["Yin"]})
        other_order = ["D1", "Yin", "Yang", "D2"]
        self.assertEqual(self.check(self.v2, completed=other_order)["status"], "SUFFICIENT")
        self.assertEqual(self.check(self.v2, completed=other_order[:-1])["status"], "INTERRUPTED")
        partial = self.check(self.v2, completed=["D1", "Yang"],
                             expansions={"Yang": self.v2["expansions"]["Yang"]})
        self.assertEqual(partial["status"], "INTERRUPTED")

    def test_each_branch_has_its_own_clock(self):
        def rounds(*seconds):
            return [{"seconds": s, "covered": list(self.targets)} for s in seconds]

        for role in ("Yin", "Yang"):
            for durations in ((299,), (300, 1), (0, 300), (True, 299)):
                with self.subTest(role=role, durations=durations):
                    self.reject(self.v2, expansions=self.v2["expansions"] | {role: rounds(*durations)})
        self.reject(self.v1, expansions={"B2": rounds(299)})
        exact = {"Yin": rounds(299, 1), "Yang": rounds(300)}
        self.assertEqual(self.check(self.v2, elapsed_seconds=300, expansions=exact)["status"],
                         "SUFFICIENT")
        self.reject(self.v2, elapsed_seconds=299, expansions=exact)

    def test_every_round_covers_each_target_once(self):
        for record in (self.v1, self.v2):
            for role, rows in record["expansions"].items():
                for index in range(len(rows)):
                    for ids in (["F1"], ["F1", "F1", "F2"], ["F1", "F2", "F3"]):
                        with self.subTest(role=role, index=index, covered=ids):
                            copy = deepcopy(record)
                            copy["expansions"][role][index]["covered"] = ids
                            self.reject(copy)

    def test_unknown_partial_and_conflicting_evidence(self):
        answers = self.v1["answers"]
        self.reject(self.v1, answers={"room": answers["room"]}, sources={"S1": "Calendar"})
        answers["slot"]["facts"].pop()
        del self.v1["sources"]["S3"]
        self.reject(self.v1)  # A conflict needs both sides.
        answers["slot"]["state"] = "partial"
        self.assertEqual(self.check(self.v1)["gaps"], {"slot": "partial"})
        answers["slot"].update(state="unknown", facts=[], gap="No applicable statement found.")
        del self.v1["sources"]["S2"]
        self.assertEqual(self.check(self.v1)["status"], "LIMIT_REACHED")
        answers["slot"]["gap"] = ""
        self.reject(self.v1)
        answers["slot"].update(state="covered", gap=None)
        self.reject(self.v1)

    def test_claim_and_reference_integrity(self):
        self.reject(self.v2, sources=self.v2["sources"] | {"S6": "A new URL"})
        fact = self.v2["answers"]["room"]["facts"][0]
        for refs in ([], ["absent"], ["S1", "S1"]):
            fact["refs"] = refs
            self.reject(self.v2)
        fact["refs"] = ["S1"]
        self.v2["answers"]["slot"]["facts"].append(fact | {"claim": fact["claim"].replace(" ", "  ")})
        self.reject(self.v2)

    def test_auditor_rejection_and_uncertainty(self):
        for name in ("search_protocol", "scope", "support", "deduplicated",
                     "contradictions_preserved", "evidence_only"):
            for value in (False, None):
                with self.subTest(check=name, value=value):
                    result = self.check(self.v2, audit=self.v2["audit"] | {name: value})
                    self.assertEqual(result["status"], "UNVERIFIED")
                    self.assertEqual(result["unverified_checks"], [name])
        self.reject(self.v2, audit=self.v2["audit"] | {"support": 1})
        self.v1["answers"]["slot"]["gap"] = "Advice sentinel"
        self.v1["audit"]["evidence_only"] = False
        self.assertNotIn("Advice sentinel", json.dumps(self.check(self.v1)))

    def test_reject_legacy_and_unexpected_fields(self):
        self.reject(load(ROOT / "archive/v0.1/examples/handoff.json"))
        self.reject(self.v2, recommendation="Out of scope")
        self.reject(self.v2, version="0.1")
        self.reject(self.v2, expansions=self.v2["expansions"] | {"B2": []})
        self.v2["answers"]["room"]["facts"][0]["next_action"] = "Out of scope"
        self.reject(self.v2)

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, "-B", ROOT / "vada.py", EXAMPLES / "brief.json",
                                   EXAMPLES / "targets.json", *args], capture_output=True, text=True)

        digest = run()
        self.assertEqual(digest.returncode, 0, digest.stderr)
        self.assertEqual(json.loads(digest.stdout), {"input_sha256": self.v2["input_sha256"]})
        result = run(EXAMPLES / "v2.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), self.check(self.v2))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "duplicate.json"
            original = (EXAMPLES / "v2.json").read_text(encoding="utf-8")
            path.write_text('{"version":"1.0",' + original[1:], encoding="utf-8")
            invalid = run(path)
            self.assertEqual(invalid.returncode, 2)
            self.assertIn("Repeated JSON key", invalid.stderr)
            self.assertEqual(invalid.stdout, "")
            self.assertEqual(run(path.with_name("absent.json")).returncode, 2)


if __name__ == "__main__":
    unittest.main()
