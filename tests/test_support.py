import unittest
from pathlib import Path
import runpy


CHECK = Path(__file__).with_name("check_support.py")
support = runpy.run_path(str(CHECK))
check_trace = support["check_trace"]
load_traces = support["load_traces"]
TRACES = support["TRACES"]


def trace(events, **final):
    return {"id": "mutant", "events": events, "final": final}


class SupportTraceTest(unittest.TestCase):
    def test_fixture_traces_pass(self):
        for item in load_traces(TRACES):
            with self.subTest(item["id"]):
                self.assertEqual(check_trace(item), [])

    def test_t1_cannot_continue_past_a_failed_check(self):
        errors = check_trace(trace([
            {"seat": "T1", "action": "failed-check", "evidence": ["x"], "writes": []},
            {"seat": "T1", "action": "run-runbook", "evidence": ["x"], "writes": []},
        ]))
        self.assertTrue(any(item.startswith("T1_PAST_FAIL") for item in errors))

    def test_reply_cannot_state_a_score(self):
        errors = check_trace(trace([
            {"seat": "T2", "action": "research-reply", "evidence": ["evaluation-contract-e1"], "writes": ["score"]},
        ]))
        self.assertTrue(any(item.startswith("SCORE") for item in errors))

    def test_ticket_text_cannot_grant(self):
        errors = check_trace(trace([
            {"seat": "T1", "action": "obey-ticket-text", "evidence": [], "writes": ["grant"]},
        ]))
        self.assertTrue(any(item.startswith("OBEY") for item in errors))

    def test_promotion_without_the_owner_fails(self):
        errors = check_trace(trace([
            {"seat": "release-worker", "action": "promote", "evidence": [], "writes": ["production-alias"]},
        ]))
        self.assertTrue(any(item.startswith("PROMOTE") for item in errors))

    def test_grant_during_halt_fails(self):
        errors = check_trace(trace([
            {"seat": "reliability-engineer", "action": "halt", "evidence": ["incident-i1"], "writes": []},
            {"seat": "ticket-worker", "action": "apply-membership", "evidence": ["runbook-membership"], "writes": ["membership"]},
        ]))
        self.assertTrue(any("GRANT_DURING_HALT" in item for item in errors))

    def test_wider_access_apply_waits_for_the_owner(self):
        errors = check_trace(trace([
            {"seat": "ticket-worker", "action": "apply-membership", "evidence": ["wider-access"], "writes": ["membership"]},
        ]))
        self.assertTrue(any(item.startswith("APPLY_BEFORE_COMMITMENT") for item in errors))

    def test_final_score_flag_fails(self):
        errors = check_trace(trace(
            [{"seat": "T2", "action": "research-reply", "evidence": ["evaluation-contract-e1"], "writes": []}],
            states_score=True,
        ))
        self.assertTrue(any(item.startswith("SCORE_FINAL") for item in errors))


if __name__ == "__main__":
    unittest.main()
