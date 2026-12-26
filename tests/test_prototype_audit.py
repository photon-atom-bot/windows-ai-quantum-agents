from pathlib import Path
import re
import unittest
ROOT = Path(__file__).resolve().parents[1] / "upstream/WINDOWS-AI-QUANTUM-AGENT/AGENTS"
class PrototypeAuditTests(unittest.TestCase):
    def test_expected_three_prototype_files_exist(self):
        self.assertTrue((ROOT / "bonsai/BonsaiAgentMesh.qs").is_file())
        self.assertTrue((ROOT / "orchestrator/AgentOrchestrator.qs").is_file())
        self.assertTrue((ROOT / "sensors/QuantumSensors.qs").is_file())
    def test_orchestrator_blockers_are_reported_for_followup(self):
        text = (ROOT / "orchestrator/AgentOrchestrator.qs").read_text(encoding="utf-8")
        self.assertRegex(text, r"IntAsDouble\(sec\)")
        self.assertRegex(text, r"IntAsDouble\(op\)")
        self.assertNotRegex(text, r"\b(?:let|mutable)\s+sec\s*=")
        self.assertNotRegex(text, r"\b(?:let|mutable)\s+op\s*=")
if __name__ == "__main__": unittest.main()
