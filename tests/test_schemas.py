"""Contract regressions: valid fixtures must pass and unsafe shapes must fail."""

import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.task = read("examples/Example_Task_Envelope.json")
        cls.log = read("examples/Example_Run_Log.json")
        cls.validators = {
            kind: Draft202012Validator(
                read(f"templates/schemas/{name}_Schema.json"),
                format_checker=FormatChecker(),
            )
            for kind, name in (("task", "Task_Envelope"), ("log", "Run_Log"))
        }

    def assert_invalid(self, kind, value):
        self.assertFalse(self.validators[kind].is_valid(value), value)

    def test_all_examples_validate_and_all_statuses_are_represented(self):
        statuses = set()
        for path in (ROOT / "examples").glob("*.json"):
            with self.subTest(path=path.name):
                data = json.loads(path.read_text(encoding="utf-8"))
                kind = "log" if "Run_Log" in path.name else "task"
                self.validators[kind].validate(data)
                if kind == "log":
                    statuses.add(data["status"])
        expected = set(self.validators["log"].schema["properties"]["status"]["enum"])
        self.assertEqual(statuses, expected)

    def test_required_fields_cannot_be_omitted(self):
        for kind, valid in (("task", self.task), ("log", self.log)):
            for field in self.validators[kind].schema["required"]:
                with self.subTest(kind=kind, field=field):
                    data = copy.deepcopy(valid)
                    del data[field]
                    self.assert_invalid(kind, data)

    def test_task_cannot_disable_or_omit_any_guardrail(self):
        for flag in self.task["constraints"]:
            for value in (False, "true", None, "missing"):
                with self.subTest(flag=flag, value=value):
                    data = copy.deepcopy(self.task)
                    if value == "missing":
                        del data["constraints"][flag]
                    else:
                        data["constraints"][flag] = value
                    self.assert_invalid("task", data)

    def test_unknown_fields_are_rejected_at_contract_boundaries(self):
        for kind, valid in (("task", self.task), ("log", self.log)):
            data = copy.deepcopy(valid)
            data["model_claimed_approval"] = True
            self.assert_invalid(kind, data)
        for key in ("audit", "constraints"):
            kind = "log" if key == "audit" else "task"
            data = copy.deepcopy(self.log if kind == "log" else self.task)
            data[key]["unexpected"] = "value"
            self.assert_invalid(kind, data)
        data = copy.deepcopy(self.log)
        data["audit"]["tool_calls"][0]["authorization_header"] = "not-a-real-secret"
        self.assert_invalid("log", data)

    def test_nonblank_strings_and_version_are_enforced(self):
        for kind, valid in (("task", self.task), ("log", self.log)):
            for value in ("", " \t\n", None, 42):
                data = copy.deepcopy(valid)
                data["run_id"] = value
                self.assert_invalid(kind, data)
            data = copy.deepcopy(valid)
            data["schema_version"] = "0.9"
            self.assert_invalid(kind, data)

    def test_missing_selection_is_valid_at_intake_but_values_are_typed(self):
        data = copy.deepcopy(self.task)
        del data["selection"]
        self.validators["task"].validate(data)
        for value in ("", "   ", 123, {"id": "x"}):
            data["selection"] = {"workspace_id": value}
            self.assert_invalid("task", data)
        data["selection"] = {" ": "sandbox"}
        self.assert_invalid("task", data)

    def test_request_must_be_nonempty_object(self):
        for request in ({}, [], "question", None):
            data = copy.deepcopy(self.task)
            data["request"] = request
            self.assert_invalid("task", data)

    def test_needs_selection_requires_missing_keys_and_unresolved_target(self):
        valid = read("examples/Example_Run_Log_Needs_Selection.json")
        for missing in (None, [], [" "], ["page_id", "page_id"]):
            data = copy.deepcopy(valid)
            if missing is None:
                del data["missing_selection"]
            else:
                data["missing_selection"] = missing
            self.assert_invalid("log", data)
        data = copy.deepcopy(valid)
        data["audit"]["selection_confirmed"] = True
        self.assert_invalid("log", data)
        data = copy.deepcopy(self.log)
        data["missing_selection"] = ["page_id"]
        self.assert_invalid("log", data)

    def test_error_requires_a_real_error_and_other_statuses_reject_errors(self):
        for status in self.validators["log"].schema["properties"]["status"]["enum"]:
            if status == "needs_selection":
                data = read("examples/Example_Run_Log_Needs_Selection.json")
            else:
                data = copy.deepcopy(self.log)
                data["status"] = status
            data["errors"] = [] if status == "error" else ["operation failed"]
            self.assert_invalid("log", data)
        data = copy.deepcopy(self.log)
        data.update(status="error", errors=[" "])
        self.assert_invalid("log", data)

    def test_gate_and_fallback_logs_cannot_hide_write_calls(self):
        for status in ("needs_selection", "needs_confirmation", "no_knowledge", "refused"):
            data = copy.deepcopy(self.log)
            data["status"] = status
            if status == "needs_selection":
                data["missing_selection"] = ["page_id"]
                data["audit"]["selection_confirmed"] = False
            data["audit"]["tool_calls"] = [
                {"name": "create_record", "operation": "write", "outcome": "succeeded"}
            ]
            with self.subTest(status=status):
                self.assert_invalid("log", data)

    def test_only_error_can_contain_failed_or_unknown_tool_outcomes(self):
        for status in ("ok", "needs_selection", "needs_confirmation", "no_knowledge", "refused"):
            for outcome in ("failed", "unknown"):
                data = copy.deepcopy(self.log)
                data["status"] = status
                data["audit"]["tool_calls"][0]["outcome"] = outcome
                if status == "needs_selection":
                    data["missing_selection"] = ["page_id"]
                    data["audit"]["selection_confirmed"] = False
                with self.subTest(status=status, outcome=outcome):
                    self.assert_invalid("log", data)
        data = copy.deepcopy(self.log)
        data.update(status="error", errors=["WRITE_OUTCOME_UNKNOWN"])
        data["audit"]["tool_calls"] = [
            {"name": "create_record", "operation": "write", "outcome": "unknown"}
        ]
        self.validators["log"].validate(data)

    def test_log_status_timestamp_and_audit_are_checked(self):
        for field, value in (
            ("status", "complete"), ("timestamp", "yesterday"),
            ("timestamp", "2026-02-30T10:00:00Z"),
            ("timestamp", "2026-12-20T10:00:00"), ("audit", {}),
        ):
            with self.subTest(field=field, value=value):
                data = copy.deepcopy(self.log)
                data[field] = value
                self.assert_invalid("log", data)
        data = copy.deepcopy(self.log)
        data["audit"]["tool_calls"] = 1
        self.assert_invalid("log", data)


if __name__ == "__main__":
    unittest.main()
