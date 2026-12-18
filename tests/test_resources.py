#!/usr/bin/env python3
"""Automated tests for the Free AI Prompt Starter Kit.

Run with: python3 -m unittest tests/test_resources.py -v
or: python3 tests/test_resources.py
"""
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestProjectStructure(unittest.TestCase):
    """Verify all expected files exist."""

    REQUIRED_FILES = [
        "README.md",
        "LICENSE",
        "index.html",
        "assets/style.css",
        "assets/script.js",
        "idea.md",
        "printable/comparison-sheet.md",
        "printable/comparison-sheet.html",
        "printable/maintenance-checklist.md",
        "printable/maintenance-checklist.html",
        "maintenance/checklist.md",
        "maintenance/link-checker.py",
    ]

    RESOURCE_MARKDOWN_FILES = [
        "resources/cheatsheets/prompt-engineering-basics.md",
        "resources/cheatsheets/few-shot-prompting.md",
        "resources/cheatsheets/chain-of-thought.md",
        "resources/cheatsheets/local-llm-prompting.md",
        "resources/templates/code-generation.md",
        "resources/templates/writing-assistance.md",
        "resources/templates/data-analysis.md",
        "resources/templates/automation.md",
        "resources/guides/getting-started.md",
        "resources/guides/local-llm-setup.md",
        "resources/guides/prompt-optimization.md",
        "resources/guides/evaluating-outputs.md",
        "resources/local-llm-starter-packs/ollama-quickstart.md",
        "resources/local-llm-starter-packs/llama-cpp-guide.md",
        "resources/local-llm-starter-packs/hardware-requirements.md",
    ]

    def test_required_files_exist(self):
        """All required project files must exist."""
        for rel_path in self.REQUIRED_FILES:
            full_path = ROOT / rel_path
            self.assertTrue(
                full_path.exists(),
                f"Missing required file: {rel_path}"
            )

    def test_resource_markdown_files_exist(self):
        """All resource markdown files must exist."""
        for rel_path in self.RESOURCE_MARKDOWN_FILES:
            full_path = ROOT / rel_path
            self.assertTrue(
                full_path.exists(),
                f"Missing resource file: {rel_path}"
            )


class TestReadmeContent(unittest.TestCase):
    """Verify README has required sections."""

    def setUp(self):
        self.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_has_usage_section(self):
        """README must have a Usage section."""
        self.assertIn("## Usage", self.readme,
                      "README missing '## Usage' section")

    def test_has_copy_paste_commands(self):
        """Usage section must have copy-paste commands."""
        # Check for code blocks with commands
        self.assertRegex(
            self.readme,
            r"```(?:bash|sh)?\s*\n.*git clone|cd |python|open",
            "README missing copy-paste commands in code blocks"
        )

    def test_credits_asdale(self):
        """README must credit Asdale Dynamics, LLC."""
        self.assertIn("Asdale Dynamics, LLC", self.readme,
                      "README missing credit to Asdale Dynamics, LLC")


class TestLicenseContent(unittest.TestCase):
    """Verify LICENSE has correct copyright line."""

    def setUp(self):
        self.license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")

    def test_has_mit_license(self):
        """LICENSE must be MIT License."""
        self.assertIn("MIT License", self.license_text)

    def test_has_exact_copyright_line(self):
        """Copyright line must be exact."""
        self.assertIn(
            "Copyright (c) 2026 Asdale Dynamics, LLC",
            self.license_text,
            "LICENSE missing exact copyright line"
        )

    def test_no_personal_data(self):
        """LICENSE must not contain personal data."""
        # Check for common PII patterns - emails, phone numbers
        email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"
        self.assertNotRegex(self.license_text, email_pattern,
                           "LICENSE contains email address (PII)")


class TestNoStubsOrPlaceholders(unittest.TestCase):
    """Verify no stub content, TODOs, or placeholders."""

    SKIP_FILES = {"idea.md", "STATUS.md"}

    def get_all_text_files(self):
        """Get all .md and .html files excluding known stubs."""
        files = []
        for pattern in ["**/*.md", "**/*.html"]:
            for f in ROOT.rglob(pattern):
                rel = f.relative_to(ROOT)
                if rel.parts[0] not in {".git"}:
                    files.append(f)
        return files

    def test_no_todos(self):
        """No TODO placeholders in content files."""
        for filepath in self.get_all_text_files():
            if filepath.name in self.SKIP_FILES:
                continue
            content = filepath.read_text(encoding="utf-8", errors="ignore")
            self.assertNotRegex(
                content,
                r"(?i)TODO|FIXME|XXX|PLACEHOLDER|Lorem ipsum",
                f"{filepath.relative_to(ROOT)} contains placeholder/stub text"
            )

    def test_no_empty_markdown(self):
        """Markdown files must have substantial content."""
        for filepath in ROOT.rglob("**/*.md"):
            content = filepath.read_text(encoding="utf-8", errors="ignore")
            stripped = re.sub(r"#+\s*", "", content)
            stripped = re.sub(r"[`\*\#\-\|\[\]\(\)]", "", stripped)
            stripped = stripped.strip()
            self.assertGreater(
                len(stripped),
                50,
                f"{filepath.relative_to(ROOT)} is too short (likely a stub)"
            )


class TestHtmlValidity(unittest.TestCase):
    """Verify HTML files are well-formed enough."""

    def test_index_html_structure(self):
        """index.html must have required structural elements."""
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("<title>", html)
        self.assertIn('href="assets/style.css"', html)
        self.assertIn('src="assets/script.js"', html)
        self.assertIn('href="resources/', html)  # links to resources
        self.assertIn("Asdale Dynamics, LLC", html)  # credit in footer

    def test_printable_html_structure(self):
        """Printable HTML files must have structure."""
        for f in ["printable/comparison-sheet.html", "printable/maintenance-checklist.html"]:
            html = (ROOT / f).read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", html)
            self.assertIn("<title>", html)


class TestInternalLinks(unittest.TestCase):
    """Verify internal markdown links resolve to existing files."""

    def test_markdown_internal_links(self):
        """All [text](file.md) links in markdown must point to existing files."""
        pattern = re.compile(r"\[([^\]]*)\]\(([^)]+\.md)\)")
        broken = []

        for md_file in ROOT.rglob("**/*.md"):
            content = md_file.read_text(encoding="utf-8", errors="ignore")
            for match in pattern.finditer(content):
                target = match.group(2)
                # Skip external URLs
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                link_path = (md_file.parent / target).resolve()
                if not link_path.exists():
                    broken.append(f"{md_file.relative_to(ROOT)} -> {target}")

        self.assertEqual(
            len(broken), 0,
            f"Broken internal links found:\n" + "\n".join(broken)
        )


class TestIdeaMd(unittest.TestCase):
    """Verify idea.md has required labeled lines and verdict."""

    def test_idea_has_required_lines(self):
        """idea.md must have Problem, Who, Today, Alternatives, Why this wins, VERDICT."""
        content = (ROOT / "idea.md").read_text(encoding="utf-8")
        required_labels = [
            "Problem:",
            "Who:",
            "Today:",
            "Alternatives:",
            "Why this wins:",
            "VERDICT:",
        ]
        for label in required_labels:
            self.assertIn(label, content,
                         f"idea.md missing required label: {label}")

    def test_verdict_is_build(self):
        """Verdict must be BUILD (we built it)."""
        content = (ROOT / "idea.md").read_text(encoding="utf-8")
        self.assertRegex(
            content,
            r"VERDICT:\s*BUILD",
            "idea.md verdict must be VERDICT: BUILD"
        )


class TestNoApiKeys(unittest.TestCase):
    """Verify no secrets or API keys in any files."""

    def test_no_api_keys(self):
        """No files should contain obvious API key patterns."""
        patterns = [
            r"(?i)(sk-|API[_-]?key|SECRET|PASSWORD)\s*[:=]\s*['\"]?[A-Za-z0-9]{20,}",
        ]
        for filepath in ROOT.rglob("*"):
            if filepath.is_dir() or filepath.name == ".git":
                continue
            if filepath.suffix in {".pyc", ".png", ".jpg", ".woff", ".woff2"}:
                continue
            try:
                content = filepath.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for pattern in patterns:
                self.assertNotRegex(
                    content,
                    pattern,
                    f"{filepath.relative_to(ROOT)} may contain API key/secret"
                )


def main():
    """Run all tests and exit with appropriate code."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestProjectStructure))
    suite.addTests(loader.loadTestsFromTestCase(TestReadmeContent))
    suite.addTests(loader.loadTestsFromTestCase(TestLicenseContent))
    suite.addTests(loader.loadTestsFromTestCase(TestNoStubsOrPlaceholders))
    suite.addTests(loader.loadTestsFromTestCase(TestHtmlValidity))
    suite.addTests(loader.loadTestsFromTestCase(TestInternalLinks))
    suite.addTests(loader.loadTestsFromTestCase(TestIdeaMd))
    suite.addTests(loader.loadTestsFromTestCase(TestNoApiKeys))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    sys.exit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()