import copy
import unittest
from pathlib import Path
import runpy
import threading


PROTO = Path(__file__).resolve().parents[1] / "environment-binding" / "binding_prototype.py"
binding = runpy.run_path(str(PROTO))
EXAMPLE = binding["EXAMPLE"]
mutants = binding["mutants"]
validate = binding["validate"]
authorize = binding["authorize"]
execute = binding["execute"]
CALL = binding["CALL"]
APPROVAL = binding["APPROVAL"]
CONTROL = binding["CONTROL"]


class BindingTest(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(validate(EXAMPLE), [])

    def test_each_mutant_fails(self):
        for name, record in mutants().items():
            with self.subTest(name=name):
                self.assertTrue(validate(record), name)

    def test_valid_tool_call_passes(self):
        self.assertEqual(authorize(CALL, APPROVAL, set()), [])

    def test_model_cannot_expand_its_tool_capability(self):
        for seat in ("intake-coordinator", "training-worker", "ticket-worker", "unknown-seat"):
            with self.subTest(seat=seat):
                call = {**CALL, "seat": seat}
                self.assertIn("TOOL_CAPABILITY", authorize(call, APPROVAL, set()))

    def test_approval_binds_the_exact_release_and_environment(self):
        for field in ("environment_id", "template_digest", "model_version"):
            with self.subTest(field=field):
                call = {**CALL, field: "attacker-controlled-value"}
                self.assertIn(f"APPROVAL_BINDING {field}", authorize(call, APPROVAL, set()))

    def test_input_text_cannot_approve_or_replay(self):
        approval = {**APPROVAL, "channel": "ticket-text"}
        self.assertIn("APPROVAL_CHANNEL", authorize(CALL, approval, set()))
        self.assertIn("APPROVAL_REPLAY", authorize(CALL, APPROVAL, {APPROVAL["approval_id"]}))

    def test_missing_bindings_fail_closed(self):
        call = copy.deepcopy(CALL)
        approval = copy.deepcopy(APPROVAL)
        del call["environment_id"]
        del approval["approval_id"]
        errors = authorize(call, approval, set())
        self.assertIn("APPROVAL_BINDING environment_id", errors)
        self.assertIn("APPROVAL_MISSING", errors)

    def test_approval_cannot_change_trusted_environment(self):
        call = {**CALL, "environment_id": "attacker-prod"}
        approval = {**APPROVAL, "environment_id": "attacker-prod"}
        errors = authorize(call, approval, set())
        self.assertIn("CONTROL_BINDING environment_id", errors)
        self.assertNotIn("APPROVAL_BINDING environment_id", errors)

    def test_authenticated_worker_cannot_claim_another_seat(self):
        control = {**CONTROL, "authenticated_identity": "worker-intake-1"}
        self.assertIn("IDENTITY", authorize(CALL, APPROVAL, set(), control))

    def test_approval_binds_operation_artifact_and_all_arguments(self):
        for call, approval in (
            ({**CALL, "seat": "ticket-worker", "tool": "membership:apply"}, APPROVAL),
            ({**CALL, "artifact_digest": "sha256:attacker-artifact"}, APPROVAL),
            ({**CALL, "alias": "attacker-alias"}, APPROVAL),
            ({**CALL, "recipient": "attacker@example.com"}, APPROVAL),
        ):
            with self.subTest(call=call):
                self.assertIn("APPROVAL_ARGUMENTS", authorize(call, approval, set()))
        self.assertIn(
            "APPROVAL_OPERATION",
            authorize({**CALL, "seat": "ticket-worker", "tool": "membership:apply"}, APPROVAL, set()),
        )

    def test_intake_sources_and_recipient_are_task_scoped(self):
        control = {
            **CONTROL,
            "authenticated_identity": "worker-intake-1",
            "identity": {"intake-coordinator": "worker-intake-1"},
            "task": {"worker-intake-1": "outcome-1"},
            "source_ids": {"worker-intake-1": {"source-1"}},
            "recipient": {"worker-intake-1": "brief-destination-1"},
        }
        call = {**CALL, "seat": "intake-coordinator", "tool": "brief:draft", "source_ids": ["source-1"], "recipient": "brief-destination-1"}
        for changes in ({"source_ids": ["other-customer-source"]}, {"recipient": "attacker@example.com"}, {"source_ids": "source-1"}):
            with self.subTest(changes=changes):
                self.assertTrue(authorize({**call, **changes}, APPROVAL, set(), control))

    def test_administration_owner_approves_scoped_ticket_target(self):
        control = {
            **CONTROL,
            "authenticated_identity": "ticket-worker-1",
            "identity": {"ticket-worker": "ticket-worker-1"},
            "task": {"ticket-worker-1": "apply-1"},
        }
        call = {**CALL, "seat": "ticket-worker", "tool": "membership:apply", "ticket": "ticket-1", "target": "person-1"}
        approval = {**APPROVAL, "owner": EXAMPLE["administration_owner"]}
        self.assertTrue(authorize(call, APPROVAL, set(), control))
        self.assertTrue(authorize({**call, "ticket": "ticket-2"}, approval, set(), control))

    def test_halt_revocation_and_expiry_deny(self):
        self.assertIn("CONTROL_HALT", authorize(CALL, APPROVAL, set(), {**CONTROL, "halted": True}))
        control = {**CONTROL, "revoked_identities": {"worker-release-1"}}
        self.assertIn("IDENTITY_REVOKED", authorize(CALL, APPROVAL, set(), control))
        self.assertIn("APPROVAL_EXPIRED", authorize(CALL, {**APPROVAL, "expires_at": 1}, set()))

    def test_malformed_input_denies_without_throwing(self):
        for call, approval in (
            (None, APPROVAL),
            (CALL, None),
            ({**CALL, "seat": ["release-worker"]}, APPROVAL),
            (CALL, {**APPROVAL, "approval_id": ["approval-1"]}),
            ({**CALL, "argument": {"unserializable"}}, APPROVAL),
        ):
            with self.subTest(call=call, approval=approval):
                self.assertTrue(authorize(call, approval, set()))

    def test_only_one_concurrent_execution_consumes_approval(self):
        used = set()
        lock = threading.Lock()
        barrier = threading.Barrier(2)
        results = []

        def contend():
            barrier.wait()
            results.append(execute(CALL, APPROVAL, used, lock))

        workers = [threading.Thread(target=contend) for _ in range(2)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        self.assertEqual(sum(not result for result in results), 1)
        self.assertEqual(sum("APPROVAL_REPLAY" in result for result in results), 1)


if __name__ == "__main__":
    unittest.main()
