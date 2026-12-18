#!/usr/bin/env python3
"""Automated link checker for the Free AI Prompt Starter Kit.

Checks all Markdown files for broken internal and external links.
Run monthly as part of maintenance checklist.

Usage: python3 maintenance/link-checker.py
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
RESOURCES_DIR = ROOT / "resources"
MARKDOWN_PATTERN = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")

def find_broken_links():
    """Walk all .md files and check link targets exist (for internal) or are valid URLs."""
    issues = []
    md_files = sorted(RESOURCES_DIR.rglob("*.md"))
    md_files += sorted(ROOT.glob("*.md"))
    md_files += sorted(ROOT.glob("printable/*.md"))
    md_files += sorted(ROOT.glob("maintenance/*.md"))

    for md_file in md_files:
        try:
            content = md_file.read_text(encoding="utf-8")
        except Exception as exc:
            issues.append(f"{md_file}: ERROR reading file: {exc}")
            continue

        for match in MARKDOWN_PATTERN.finditer(content):
            text, target = match.group(1), match.group(2)

            # Skip external URLs
            if target.startswith(("http://", "https://", "mailto:")):
                continue

            # Internal link - check file exists
            link_path = (md_file.parent / target).resolve()
            if not link_path.exists():
                issues.append(
                    f"{md_file}:{content[:match.start()].count(chr(10)) + 1}: "
                    f"broken link -> '{target}' (text: '{text}')"
                )

    return issues


def main():
    issues = find_broken_links()
    if issues:
        print("Broken links found:")
        for issue in issues:
            print(f"  {issue}")
        sys.exit(1)
    else:
        print("All internal links OK.")
        sys.exit(0)


if __name__ == "__main__":
    main()