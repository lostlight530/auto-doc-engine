#!/usr/bin/env python3
"""Executable documentation tests — 可执行文档测试

Python code blocks embedded in the repository's Markdown documentation are
living examples: this suite parses each document through the same mistune AST
layer used at runtime, extracts every ```python fenced block, and executes it
in an isolated namespace with a temporary working directory. Examples that
rot (API drift, renamed symbols, wrong output) fail here instead of failing
the reader.

Conventions / 约定:
- Only blocks fenced as ```python are executed; other languages are ignored.
- A block whose first non-empty line is ``# doc-example: skip`` is documented
  but not executed (for examples that need external tools such as pandoc).
- Each block runs with the repository root already importable and ``os.chdir``
  pointed at a fresh temporary directory.
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from core.ast_engine import MarkdownParser, NodeType

REPO_ROOT = Path(__file__).resolve().parents[1]

#: Documentation files whose python blocks must stay executable.
DOCUMENTS = [
    "README.md",
    "README_zh.md",
    "docs/01-source-and-explanation/ARCHITECTURE.md",
    "docs/01-source-and-explanation/ARCHITECTURE_zh.md",
]

SKIP_MARKER = "# doc-example: skip"


def extract_python_blocks(markdown_text: str):
    """Yield python code blocks from a Markdown document via the AST layer."""
    parser = MarkdownParser()
    root = parser.parse(markdown_text)
    blocks = []

    def walk(node):
        if node.type == NodeType.CODE_BLOCK:
            lang = (node.attributes.get("language") or "").strip().lower()
            if lang == "python":
                blocks.append(node.content or "")
        for child in node.children:
            walk(child)

    walk(root)
    return blocks


class ExecutableDocExamplesTests(unittest.TestCase):
    def test_every_python_block_in_docs_executes(self):
        executed = 0
        for rel_path in DOCUMENTS:
            doc_path = REPO_ROOT / rel_path
            text = doc_path.read_text(encoding="utf-8")
            blocks = extract_python_blocks(text)
            for i, code in enumerate(blocks):
                first_line = next((l for l in code.splitlines() if l.strip()), "")
                if first_line.strip() == SKIP_MARKER:
                    continue
                label = f"{rel_path}#python[{i}]"
                with self.subTest(example=label):
                    with tempfile.TemporaryDirectory() as tmp:
                        cwd = os.getcwd()
                        namespace = {"__name__": "__doc_example__"}
                        try:
                            os.chdir(tmp)
                            data_dir = Path("data")
                            data_dir.mkdir()
                            (data_dir / "research.yaml").write_text(
                                "title: Documentation fixture\n",
                                encoding="utf-8",
                            )
                            template_dir = Path("templates") / "jinja2"
                            template_dir.mkdir(parents=True)
                            (template_dir / "paper_summary.j2").write_text(
                                "# {{ title }}\n",
                                encoding="utf-8",
                            )
                            Path("report.md").write_text(
                                "# Documentation fixture\n",
                                encoding="utf-8",
                            )
                            exec(compile(code, label, "exec"), namespace)
                        finally:
                            os.chdir(cwd)
                    executed += 1
        self.assertGreater(
            executed, 0,
            "documentation must contain at least one executable python example",
        )


class ShippedTemplateDateTests(unittest.TestCase):
    def test_only_declared_generation_dates_are_emitted(self):
        from core.renderer import DataBindingEngine
        from core.frontmatter import parse_frontmatter, validate_document
        engine = DataBindingEngine(str(REPO_ROOT / "templates" / "jinja2"))
        context = {
            "paper": {"title": "Test paper", "authors": [], "keywords": [], "abstract": "Abstract"},
            "project": {"name": "Test project", "status": "active"},
            "period": "2027-W01", "tasks": [], "avg_progress": 0,
            "risks": [], "next_plans": [], "findings": [], "claims": [],
            "milestones": [], "blockers": [], "health_metrics": [],
        }
        for template in ("paper_summary.j2", "project_status.j2", "weekly_report.j2"):
            for unknown in ({}, {"generated_at": ""}, {"generated_at": None}):
                with self.subTest(template=template, unknown=unknown):
                    output = engine.render(template, {**context, **unknown})
                    self.assertNotIn("updated", parse_frontmatter(output))
                    self.assertFalse([x for x in validate_document(template, output)
                                      if x.field == "updated"])
            with self.subTest(template=template, supplied=True):
                dated = engine.render(template, {**context, "generated_at": "2027-01-01"})
                self.assertEqual(str(parse_frontmatter(dated)["updated"]), "2027-01-01")


if __name__ == '__main__':
    unittest.main()

