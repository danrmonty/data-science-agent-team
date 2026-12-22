import importlib.util
import unittest
from pathlib import Path

import yaml

from rollout.catalog import chain, filled, load
from rollout.deployment import blank, next_question
from rollout.infrastructure import first_gap
from rollout.platform import next_question as platform_question


ROOT = Path(__file__).resolve().parents[1]


class RolloutTest(unittest.TestCase):
    def test_batch_chain_orders_the_gates(self):
        names = chain("batch-inference")
        self.assertLess(names.index("evaluation-contract"), names.index("model-registry"))
        self.assertLess(names.index("model-registry"), names.index("promotion-control"))
        self.assertLess(names.index("promotion-control"), names.index("batch-inference"))
        self.assertNotIn("realtime-inference", names)
        self.assertNotIn("online-learning", names)
        self.assertNotIn("governed-explanations", names)

    def test_realtime_adds_only_itself_past_batch(self):
        batch = set(chain("batch-inference"))
        realtime = chain("realtime-inference")
        self.assertEqual(set(realtime) - batch, {"realtime-inference"})

    def test_support_only_does_not_train(self):
        names = chain("support-runbooks")
        self.assertEqual(names, ["mandate", "project-records", "support-entry", "support-runbooks"])
        self.assertNotIn("training-job", names)

    def test_decision_analysis_does_not_train_or_build_data(self):
        names = chain("decision-analysis")
        self.assertEqual(
            names,
            [
                "mandate",
                "project-records",
                "question-frame",
                "source-agreement",
                "consumed-data-product",
                "decision-analysis",
            ],
        )
        for blocked in (
            "training-job",
            "feature-contract",
            "dataset-contract",
            "model-registry",
            "batch-inference",
            "shared-platform",
            "promotion-control",
        ):
            self.assertNotIn(blocked, names)

    def test_batch_starts_from_the_question_and_a_published_product(self):
        names = chain("batch-inference")
        self.assertLess(names.index("question-frame"), names.index("training-job"))
        self.assertLess(names.index("question-frame"), names.index("evaluation-contract"))
        self.assertLess(names.index("consumed-data-product"), names.index("dataset-contract"))

    def test_online_learning_is_not_the_default_path(self):
        self.assertNotIn("online-learning", chain("batch-inference"))
        self.assertIn("promotion-control", chain("online-learning"))

    def test_blank_plan_asks_for_the_outcome(self):
        plan = yaml.safe_load((ROOT / "rollout" / "deployment.yaml").read_text())
        self.assertEqual(next_question(plan), "What do you want someone to be able to do?")

    def test_example_asks_the_mandate_question(self):
        plan = yaml.safe_load((ROOT / "rollout" / "deployment.example.yaml").read_text())
        question = next_question(plan)
        self.assertEqual(question, load()["mandate"]["question"])

    def test_skip_is_not_evidence(self):
        self.assertFalse(filled("Skip"))
        self.assertFalse(filled("not sure"))
        plan = blank("batch-inference")
        plan["features"]["mandate"]["decision_owner"] = "Skip"
        self.assertEqual(next_question(plan), load()["mandate"]["question"])

    def test_answered_mandate_moves_forward(self):
        plan = blank("support-runbooks")
        plan["features"]["mandate"]["decision_owner"] = "sponsor-1"
        self.assertEqual(next_question(plan), load()["project-records"]["question"])

    def test_infrastructure_gap_is_the_first_missing_evidence(self):
        worksheet = {
            "target": "support-runbooks",
            "features": {"mandate": {"evidence": "trial-1"}},
        }
        self.assertEqual(first_gap(worksheet), "project-records")

    def test_catalog_rejects_nothing_unknown(self):
        features = load()
        self.assertIn("batch-inference", features)
        self.assertIn("support-runbooks", features)

    def test_finished_batch_chain_asks_for_a_platform_binding(self):
        self.assertIn("shared-platform", chain("batch-inference"))
        plan = blank("batch-inference")
        for name in chain("batch-inference"):
            plan["features"][name]["decision_owner"] = "owner-1"
        question = next_question(plan)
        self.assertIn("python3 -m rollout.platform", question)
        self.assertIn("handoff review", question)

    def test_finished_support_chain_does_not_bind_a_platform(self):
        self.assertNotIn("shared-platform", chain("support-runbooks"))
        plan = blank("support-runbooks")
        for name in chain("support-runbooks"):
            plan["features"][name]["decision_owner"] = "owner-1"
        question = next_question(plan)
        self.assertNotIn("rollout.platform", question)
        self.assertIn("handoff review", question)

    def test_platform_worksheet_starts_with_the_chain_question(self):
        sheet = yaml.safe_load((ROOT / "rollout" / "platform.yaml").read_text())
        self.assertIn("shared-platform", platform_question(sheet))

    def test_platform_questions_follow_one_gap_at_a_time(self):
        sheet = {"needed": "no"}
        self.assertIn("platform_supplier: none", platform_question(sheet))
        sheet = {"needed": "yes", "platform_supplier": "FILL"}
        self.assertIn("Which platform supplies", platform_question(sheet))
        sheet["platform_supplier"] = "password=hunter2"
        self.assertIn("not a credential", platform_question(sheet))
        sheet["platform_supplier"] = "Amazon SageMaker"
        sheet["prod_artifact_store"] = "s3://prod"
        self.assertIn("secret://", platform_question(sheet))
        sheet["prod_artifact_store"] = "secret://sagemaker/prod"
        sheet["nonprod_artifact_store"] = "secret://sagemaker/prod"
        self.assertIn("different handles", platform_question(sheet))

    def test_vendor_scenarios_bind_and_do_not_hold_promotion(self):
        binding = _binding_prototype()
        suppliers = set()
        for name in ("sagemaker", "datarobot", "dataiku"):
            record = yaml.safe_load((ROOT / "rollout" / "scenarios" / f"{name}.yaml").read_text())
            self.assertEqual(binding.validate(record), [])
            suppliers.add(record["platform_supplier"])
            record["promotion_tool_holders"] = [record["platform_supplier"]]
            self.assertIn("PROMOTION_TOOL", binding.validate(record))
        self.assertEqual(suppliers, {"Amazon SageMaker", "DataRobot", "Dataiku"})


def _binding_prototype():
    path = ROOT / "environment-binding" / "binding_prototype.py"
    spec = importlib.util.spec_from_file_location("binding_prototype", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    unittest.main()
