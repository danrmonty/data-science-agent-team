import unittest
from pathlib import Path
import runpy


PROTO = Path(__file__).resolve().parents[1] / "environment-binding" / "binding_prototype.py"
binding = runpy.run_path(str(PROTO))
EXAMPLE = binding["EXAMPLE"]
mutants = binding["mutants"]
validate = binding["validate"]


class BindingTest(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(validate(EXAMPLE), [])

    def test_each_mutant_fails(self):
        for name, record in mutants().items():
            with self.subTest(name=name):
                self.assertTrue(validate(record), name)


if __name__ == "__main__":
    unittest.main()
