---
name: markdown-format-corrector
description: Detects and auto-corrects common markdown formatting issues including broken links, skipped heading levels, spacing problems, and mixed list markers. Returns a corrected file and JSON report with a detailed explanation of what changed and why. Use when the user asks to inspect, clean, or audit a markdown file.
---

# Markdown Format Corrector

## When to use this skill

- User pastes or uploads a markdown file and asks to "clean up" or "fix formatting"
- You need to audit markdown for broken links, heading structure, or list consistency
- User wants to understand what formatting issues exist in their document
- The document needs to be reformatted to match standard conventions

## When NOT to use this skill

If the user's request involves any of the following, stop and decline before running the script. Respond with: "This skill handles formatting only — it cannot rewrite, rephrase, or improve the content of your document. I can fix structural issues like heading levels, spacing, and list markers, but changes to wording or meaning are out of scope."

- The user asks to rewrite, rephrase, improve tone, condense, or expand content
- The user asks for the document to "sound better", "flow better", or "be more professional"
- The user asks for editing advice or content suggestions
- The task requires judgment about meaning or structure rather than formatting rules

Do not run the script on a content-change request. Decline first, then offer to run the formatting fix instead if appropriate.

## Expected inputs

- Raw markdown text (pasted or uploaded)

## Step-by-step instructions

1. Run the script on the markdown file: `scripts/format_and_fix.py <file>`
2. Script outputs:
   - A corrected markdown file
   - A JSON report of issues found and fixed
3. Parse the JSON report
4. Explain to the user:
   - What was found (heading issues, etc.)
   - What was auto-fixed
   - What still needs manual attention
   - Why each change improves the document

## Expected output format

The user receives:
- **Corrected markdown** (ready to use)
- **Human explanation** (what changed, why it matters)
- **Summary** (# issues found, # auto-fixed, # requires manual review)

## Limitations

- Skipped heading levels are auto-corrected to `last_level + 1` (e.g., `# → ####` becomes `# → ##`)
- Cannot fix broken links without checking the live web (will flag format issues only)
- Cannot fix content-level issues (only formatting)
- Mixed list markers are normalized to the most common marker in the document
- Does not handle HTML blocks (will flag and skip)
