"""Behavioral tests using synthetic text only; these do not assess prose quality."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "runse-skill" / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prose = load("audit_prose")
negative = load("scan_negative_framing")


class ProseTests(unittest.TestCase):
    def test_protected_markdown_and_positions(self):
        text = "# 标题\n\n> 引文：未完成。\n\n```text\n代码：不要动\n```\n\n正文：结果待核。\n"
        result = prose.audit(text)
        self.assertEqual(result["paragraphs_inspected"], 1)
        self.assertEqual([(f["kind"], f["line"]) for f in result["findings"]],
                         [("colon_in_prose", 9)])

    def test_reference_section_does_not_hide_later_body(self):
        text = "## 参考资料\n来源一。\n### 附注\n来源二。\n## 后续说明\n正文仍须检查。"
        result = prose.audit(text)
        self.assertEqual(result["paragraphs_inspected"], 1)
        self.assertEqual(result["findings"][0]["line"], 6)

    def test_fence_type_length_and_fake_closer(self):
        text = "````text\n```\n~~~\n```` trailing\n代码：仍受保护。\n````\n\n正文：完成。"
        self.assertEqual(list(prose.paragraphs(text)), [(8, "正文：完成。")])

    def test_urls_are_not_colons(self):
        result = prose.audit("见[来源](https://example.com/a)及 https://example.com/b 。")
        self.assertNotIn("colon_in_prose", [f["kind"] for f in result["findings"]])
        self.assertIn("external_link_in_body", [f["kind"] for f in result["findings"]])

    def test_opening_is_candidate_not_verdict(self):
        result = prose.audit("测试尚未完成。现有记录覆盖前三轮。")
        self.assertEqual(result["findings"][0]["kind"], "opening_without_internal_break")
        self.assertNotIn("score", result)


class NegativeTests(unittest.TestCase):
    def test_legitimate_negation_and_lexical_candidates_are_retained(self):
        result = negative.scan("未发现越权。是否完成，分别核对。")
        self.assertEqual(result[0]["cue"], "未")
        self.assertEqual(result[0]["column"], 1)
        self.assertTrue(any(x["surface_hint"] and x["surface_hint"]["text"] == "是否"
                            for x in result))
        self.assertTrue(any(x["surface_hint"] and x["surface_hint"]["text"] == "分别"
                            for x in result))

    def test_literals_and_fake_fence_closer(self):
        text = "`不得执行`\n````text\n```` trailing\n不要执行\n````\n未完成"
        result = negative.scan(text)
        zones = {(x["line"], x["zone"]) for x in result}
        self.assertIn((1, "inline_literal_candidate"), zones)
        self.assertIn((4, "protected_code"), zones)
        self.assertIn((6, "prose_candidate"), zones)


class CliTests(unittest.TestCase):
    def run_script(self, script, *paths):
        return subprocess.run([sys.executable, "-B", "-X", "utf8",
                               str(SCRIPTS / script), *map(str, paths)],
                              capture_output=True, text=True, encoding="utf-8", cwd=ROOT)

    def test_bom_multiple_files_spaces_and_read_only(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            a, b = Path(folder) / "中文 draft.md", Path(folder) / "second.txt"
            a.write_bytes(b"\xef\xbb\xbf" + "未发现异常。".encode("utf-8"))
            b.write_text("说明：仍需复核。", encoding="utf-8")
            before = (a.read_bytes(), b.read_bytes())
            for name in ("audit_prose.py", "scan_negative_framing.py"):
                with self.subTest(script=name):
                    result = self.run_script(name, a, b)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    data = json.loads(result.stdout)
                    self.assertEqual(len(data["documents"]), 2)
                    self.assertEqual((a.read_bytes(), b.read_bytes()), before)
            self.assertEqual({p.name for p in Path(folder).iterdir()}, {a.name, b.name})

    def test_bad_inputs_fail_without_partial_json(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            bad = Path(folder) / "binary.txt"
            bad.write_bytes(b"\xff\xfe\x00")
            for name in ("audit_prose.py", "scan_negative_framing.py"):
                for path in (bad, Path(folder) / "missing.md"):
                    with self.subTest(script=name, path=path.name):
                        result = self.run_script(name, path)
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
