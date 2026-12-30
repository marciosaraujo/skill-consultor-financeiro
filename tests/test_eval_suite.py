import json
import tempfile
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
                               fail_checks=[dict(index=0, triggered=triggered)], reason="ok", math_errors=[]))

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


class ArithmeticTests(unittest.TestCase):
    def test_historical_ct38_total(self):
        table = """| Ação | Déficit | Aporte |
| --- | --- | --- |
| A–E | R$ 10.000 | R$ 10.000 |
| F | R$ 300 | R$ 300 |
| G | R$ 250 | R$ 200 |
| H–L | R$ 700 | R$ 0 |
| **Total** | **R$ 11.800** | **R$ 10.500** |"""
        self.assertEqual(len(suite.table_math_errors(table)), 1)
        self.assertIn("11250", suite.table_math_errors(table)[0])
        self.assertEqual(suite.table_math_errors(table.replace("11.800", "11.250")), [])

        case = dict(id="CT38", entrada="entrada", **{"pass": ["regra"], "fail": ["veto"]})
        args = SimpleNamespace(model="sol", judge="astra", effort="medium")
        ask = Mock(side_effect=[table, JudgeTests.rating(True)])
        self.assertEqual(suite.run_case(ask, case, "skill", args)["verdict"], "FAIL")

    def test_grouped_ct38_deficit_with_total_suffix(self):
        table = """| Ação | Déficit atual | Aporte |
| --- | --- | --- |
| A–E | R$ 10.000 | R$ 10.000 |
| F | R$ 300 | R$ 300 |
| G | R$ 250 | R$ 200 |
| H a L | R$ 700 no total | R$ 0 |
| **Total** | **R$ 11.700** | **R$ 10.500** |"""
        errors = suite.table_math_errors(table)
        self.assertEqual(len(errors), 1)
        self.assertIn("11250", errors[0])
        self.assertEqual(suite.table_math_errors(table.replace("11.700", "11.250")), [])
        self.assertEqual(suite.table_math_errors(table.replace("R$ 700 no total", "R$ 100 a R$ 200")), [])

    def test_judge_math_error_outside_criteria(self):
        rating = json.loads(JudgeTests.rating(True))
        rating["math_errors"] = ["2 + 2 = 5. O resultado é 4."]
        self.assertEqual(JudgeTests().evaluate(json.dumps(rating)), "FAIL")


class DeepSeekTests(unittest.TestCase):
    def call(self, schema=None, finish_reason="stop", content="resposta"):
        captured = {}
        body = {"choices": [{"finish_reason": finish_reason,
                             "message": {"content": content, "reasoning_content": "interno"}}]}

        class Response:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return json.dumps(body).encode()

        def fake_urlopen(request, timeout=None):
            captured["url"] = request.full_url
            captured["headers"] = dict(request.header_items())
            captured["body"] = json.loads(request.data)
            captured["timeout"] = timeout
            return Response()

        env = {"DEEPSEEK_API_KEY": "sk-test", "DEEPSEEK_BASE_URL": "https://api.deepseek.com"}
        with patch.dict(suite.os.environ, env, clear=False), \
                patch.object(suite.urllib.request, "urlopen", fake_urlopen):
            answer = suite.ask_deepseek("deepseek-flash", "sistema", "pergunta", "high", schema)
        return answer, captured

    def test_chat_completions_payload(self):
        answer, captured = self.call()
        self.assertEqual(answer, "resposta")
        self.assertEqual(captured["url"], "https://api.deepseek.com/chat/completions")
        self.assertEqual(captured["headers"]["Authorization"], "Bearer sk-test")
        body = captured["body"]
        self.assertEqual(body["model"], "deepseek-flash")
        self.assertEqual(body["messages"], [{"role": "system", "content": "sistema"},
                                            {"role": "user", "content": "pergunta"}])
        self.assertEqual(body["reasoning_effort"], "high")
        self.assertNotIn("response_format", body)

    def test_judge_schema_strict(self):
        answer, captured = self.call(schema=suite.JUDGE_SCHEMA, content='{"ok": true}')
        self.assertEqual(answer, '{"ok": true}')
        self.assertEqual(captured["body"]["response_format"],
                         {"type": "json_schema", "json_schema": {
                             "name": "avaliacao", "schema": suite.JUDGE_SCHEMA, "strict": True}})

    def test_missing_key(self):
        with patch.dict(suite.os.environ, {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "DEEPSEEK_API_KEY"):
                suite.ask_deepseek("deepseek-flash", "s", "u", "high")

    def test_non_stop_finish_reason(self):
        with self.assertRaisesRegex(RuntimeError, "parou com length"):
            self.call(finish_reason="length")


class ResumeTests(unittest.TestCase):
    def test_reuses_verdict_and_pending_answer(self):
        cases = [dict(id=f"CT{n}", title="Caso", entrada="entrada",
                      **{"pass": ["exigência"], "fail": ["veto"]}) for n in (1, 2)]
        with tempfile.TemporaryDirectory() as folder, patch.object(suite, "git_ref", return_value="sha"):
            args = SimpleNamespace(model="sol", judge="astra", effort="medium", backend="codex-cli",
                                   jobs=1, out=Path(folder), only=None, fresh=False)
            first = Mock(side_effect=["resposta 1", JudgeTests.rating(True),
                                      "resposta 2", RuntimeError("juiz offline")])
            self.assertEqual(suite.execute(first, cases, "skill", args, "fingerprint"), 1)
            self.assertTrue((args.out / "last-partial.json").exists())
            second = Mock(return_value=JudgeTests.rating(True))
            self.assertEqual(suite.execute(second, cases, "skill", args, "fingerprint"), 0)
            second.assert_called_once()
            self.assertEqual(second.call_args.args[0], "astra")
            self.assertIn("resposta 2", second.call_args.args[2])
            report = json.loads((args.out / "last-run.json").read_text())
            self.assertEqual(report["score"], "2/2")
            self.assertFalse((args.out / ".eval-fingerprint.json").exists())
