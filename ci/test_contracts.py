import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, ValidationError
from core_agent.contracts import latency_ok, routine_compatible, authorize
from sim.bodies import BODIES

class Contracts(unittest.TestCase):
    def test_schemas(self):
        for path in Path("spec/v1").glob("*.json"):
            Draft202012Validator.check_schema(json.loads(path.read_text()))
    def test_latency(self):
        for band, good, bad in [("reflex",19,20),("behavior",99,100),("agentic",501,500)]:
            self.assertTrue(latency_ok(band,good))
            self.assertFalse(latency_ok(band,bad))
    def test_manifest(self):
        validator=Draft202012Validator(json.loads(Path("spec/v1/manifest.schema.json").read_text()))
        for body in BODIES:
            validator.validate(body)
        with self.assertRaises(ValidationError):
            validator.validate({})
    def test_routine(self):
        self.assertFalse(routine_compatible({"valid_body_classes":["humanoid"],"required_capabilities":[]},BODIES[0]))
        self.assertFalse(authorize())
