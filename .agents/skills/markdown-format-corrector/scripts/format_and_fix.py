#!/usr/bin/env python3
"""
Markdown Format Corrector
Detects and fixes common markdown issues.
"""

import re
import json
import sys
from pathlib import Path
from typing import Tuple, Dict, List

class MarkdownFixer:
    def __init__(self):
        self.issues = []
        self.fixes_applied = []

    def check_and_fix(self, text: str) -> Tuple[str, Dict]:
        """Main entry point: detect issues and fix them."""
        fixed_text = text

        # Run each check in order
        fixed_text = self._fix_heading_consistency(fixed_text)
        fixed_text = self._fix_spacing(fixed_text)
        fixed_text = self._fix_list_consistency(fixed_text)
        fixed_text = self._check_links(fixed_text)  # reports but doesn't fix

        return fixed_text, {
            "issues_found": self.issues,
            "fixes_applied": self.fixes_applied,
            "total_issues": len(self.issues),
            "total_fixes": len(self.fixes_applied)
        }

    def _fix_heading_consistency(self, text: str) -> str:
        """Ensure headings don't skip levels. Auto-corrects skips to last_level + 1."""
        lines = text.split('\n')
        heading_pattern = re.compile(r'^(#{1,6})\s+(.+)$')

        fixed_lines = []
        last_level = 0
        for i, line in enumerate(lines):
            match = heading_pattern.match(line)
            if match:
                current_level = len(match.group(1))
                if current_level > last_level + 1:
                    corrected_level = last_level + 1
                    self.issues.append({
                        "type": "heading_skip",
                        "line": i + 1,
                        "original": current_level,
                        "corrected": corrected_level,
                        "message": f"Heading skips from {last_level} to {current_level} — corrected to {corrected_level}"
                    })
                    self.fixes_applied.append(
                        f"Corrected heading {'#' * current_level} → {'#' * corrected_level} (line {i + 1})"
                    )
                    line = '#' * corrected_level + ' ' + match.group(2)
                    last_level = corrected_level
                else:
                    last_level = current_level
            fixed_lines.append(line)

        return '\n'.join(fixed_lines)

    def _fix_spacing(self, text: str) -> str:
        """Fix common spacing issues."""
        original = text

        # Multiple blank lines → single blank line
        text = re.sub(r'\n\n\n+', '\n\n', text)
        if text != original:
            self.fixes_applied.append("Removed multiple consecutive blank lines")
            original = text

        # Heading spacing: ensure blank line before heading (except first line)
        lines = text.split('\n')
        fixed_lines = []
        for i, line in enumerate(lines):
            if re.match(r'^#{1,6}\s+', line) and i > 0 and lines[i-1].strip():
                fixed_lines.append('')
                self.fixes_applied.append(f"Added blank line before heading (line {i+1})")
            fixed_lines.append(line)

        text = '\n'.join(fixed_lines)

        # Trailing spaces at end of line
        text_stripped = re.sub(r' +\n', '\n', text)
        if text_stripped != text:
            self.fixes_applied.append("Removed trailing whitespace")
            text = text_stripped

        # Space after # in headings
        text = re.sub(r'^(#{1,6})([^ #])', r'\1 \2', text, flags=re.MULTILINE)
        if text != original:
            self.fixes_applied.append("Fixed spacing after heading markers")

        return text

    def _fix_list_consistency(self, text: str) -> str:
        """Normalize list markers (all - or all *)."""
        lines = text.split('\n')
        bullet_pattern = re.compile(r'^(\s*)[-*+]\s+')

        # Count list types
        dashes = sum(1 for line in lines if re.match(r'^\s*-\s+', line))
        stars = sum(1 for line in lines if re.match(r'^\s*\*\s+', line))
        plus = sum(1 for line in lines if re.match(r'^\s*\+\s+', line))

        # If mixed, normalize to most common
        if (dashes > 0 and stars > 0) or (dashes > 0 and plus > 0) or (stars > 0 and plus > 0):
            self.issues.append({
                "type": "mixed_list_markers",
                "message": f"Mixed list markers found: {dashes} dashes, {stars} stars, {plus} plus"
            })

            # Use most common
            most_common = max([('dashes', dashes), ('stars', stars), ('plus', plus)], key=lambda x: x[1])
            marker = '-' if most_common[0] == 'dashes' else ('*' if most_common[0] == 'stars' else '+')

            fixed_lines = []
            for line in lines:
                if bullet_pattern.match(line):
                    match = bullet_pattern.match(line)
                    indent = match.group(1)
                    content = line[match.end():]
                    fixed_lines.append(f"{indent}{marker} {content}")
                    self.fixes_applied.append(f"Normalized list marker to '{marker}'")
                else:
                    fixed_lines.append(line)

            text = '\n'.join(fixed_lines)

        return text

def main():
    if len(sys.argv) < 2:
        print("Usage: python format_and_fix.py <markdown_file>")
        sys.exit(1)

    filepath = Path(sys.argv[1])

    if not filepath.exists():
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    # Read file
    with open(filepath, 'r', encoding='utf-8') as f:
        original_text = f.read()

    # Fix
    fixer = MarkdownFixer()
    fixed_text, report = fixer.check_and_fix(original_text)

    # Save fixed version
    output_path = filepath.parent / f"{filepath.stem}_fixed.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(fixed_text)

    # Save report
    report_path = filepath.parent / f"{filepath.stem}_report.json"
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    # Print summary
    print(f"✓ Fixed version: {output_path}")
    print(f"✓ Report: {report_path}")
    print(f"\nSummary:")
    print(f"  Issues found: {report['total_issues']}")
    print(f"  Auto-fixed: {report['total_fixes']}")

    if report['issues_found']:
        print(f"\nIssues:")
        for issue in report['issues_found']:
            print(f"  - [{issue['type']}] {issue.get('message', '')}")

if __name__ == '__main__':
    main()
