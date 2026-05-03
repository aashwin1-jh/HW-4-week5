# Markdown Format Corrector Skill

A reusable AI skill that detects and fixes common markdown formatting issues and provides explaintion of the fixes.

## What It Does

Analyzes markdown for:
- **Skipped heading levels** (e.g., `# → ####` auto-corrected to `# → ##`)
- **Spacing issues** (extra blank lines, missing spaces after `#`)
- **Mixed list markers** (normalizes `-` vs `*` vs `+` to most common)

The script fixes all of these deterministically, then the AI explains the changes in plain English.

## Why This Design Works

Script handles deterministic work:
- Regex parsing for headings, lists, spacing
- Automatic fixing and normalization
- JSON report of all changes

AI handles judgment:
- Explaining why changes matter
- Contextual advice on remaining issues
- Human-readable summary


## How to Use

```bash
python .agents/skills/markdown-format-corrector/scripts/format_and_fix.py fileName.md
```
or simple prompt in terminal such as "Clean and fix file in folder using format_and_fix.py (include correct file name and folder location)"

Test files have been included for trial testing. 

Generates:
- `fileName_fixed.md` -> corrected version
- `fileName_report.json` -> detailed report of all issues and fixes


## What Worked Well

- Deterministic regex handles 80% of real cases  
- JSON report makes AI explanation traceable  
- No external dependencies (just stdlib)  
- Clear division: script detects, AI explains  

## Limitations

- Cannot verify live links (only checks format)
- Heading corrections use `last_level + 1` — may not match original intent for deeply nested docs
- Doesn't handle complex nested lists
- Skips HTML blocks (flags but doesn't modify)
- Cannot fix semantic structure (only formatting)


## Youtube Video Link:
https://youtu.be/4iqAwaBCY7o
