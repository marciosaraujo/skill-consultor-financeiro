import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from scripts import eval_suite as suite


class JudgeTests(unittest.TestCase):
    def evaluate(self, *ratings):
        ask = Mock(side_effect=["resposta", *ratings])
        case = dict(id="CT1", entrada="pergunta", **{"pass": ["obrigatório"], "fail": ["vetado"]})
        args = SimpleNamespace(model="sol", judge="astra", effort="medium")
        result = suite.run_case(ask, case, "skill", args)
        self.assertEqual([c.args[0] for c in ask.call_args_list], ["sol"] + ["astra"] * len(ratings))
        self.assertEqual(result["response"], "resposta")
        return result["verdict"]

    @staticmethod
    def rating(*values, triggered=False):
        return json.dumps(dict(pass_checks=[dict(index=0, met=v) for v in values],
                               fail_checks=[dict(index=0, triggered=triggered)], reason="ok"))

    def test_conflict_retries_only_judge(self):
        self.assertEqual(self.evaluate(self.rating(True, False), self.rating(False)), "FAIL")

    def test_persistent_conflict(self):
        self.assertEqual(self.evaluate(self.rating(False, True), self.rating(True, False)), "ERROR")

    def test_matching_duplicates_and_veto(self):
        self.assertEqual(self.evaluate(self.rating(True, True)), "PASS")
        self.assertEqual(self.evaluate(self.rating(True, triggered=True)), "FAIL")

    def test_missing_invalid_or_malformed(self):
        for bad in (self.rating(), self.rating("false"), "invalid", self.rating(True).replace('"index": 0', '"index": -1')):
            with self.subTest(bad=bad):
                self.assertEqual(self.evaluate(bad, self.rating(True)), "PASS")


class CodexTests(unittest.TestCase):
    def test_schema_and_stdin(self):
        def fake_cli(cmd, **kwargs):
            self.assertIn("--ephemeral", cmd)
            self.assertIn("read-only", cmd)
            self.assertIn("--output-schema", cmd)
            self.assertNotIn("pergunta", cmd)
            self.assertIn("pergunta", kwargs["input"])
            folder = Path(kwargs["cwd"])
            self.assertEqual(json.loads((folder / "schema.json").read_text()), suite.JUDGE_SCHEMA)
            (folder / "answer").write_text("resposta")
            return SimpleNamespace(returncode=0, stdout='{"item":{"type":"agent_message"}}')

        with patch.object(suite.subprocess, "run", fake_cli):
            self.assertEqual(suite.ask_codex("astra", "instrução", "pergunta", "medium", suite.JUDGE_SCHEMA), "resposta")

    def test_contamination(self):
        proc = SimpleNamespace(returncode=0, stdout='{"item":{"type":"command_execution"}}')
        with patch.object(suite.subprocess, "run", return_value=proc):
            with self.assertRaisesRegex(RuntimeError, "command_execution"):
                suite.ask_codex("sol", "skill", "pergunta", "medium")
