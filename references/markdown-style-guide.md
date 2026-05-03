# Markdown Style Guide

Reference rules enforced by the `markdown-format-corrector` skill.

---

## Headings

- Use ATX-style headings (`#`, `##`, `###`) — not Setext underlines (`===`, `---`)
- Always include a single space after the `#` markers: `## My Heading`, not `##My Heading`
- Do not skip heading levels — `#` must be followed by `##`, not `###` or deeper
- Every heading should be preceded by a blank line (except the very first line of the file)

**Bad heading format example:**
```markdown
# Title
### Section   ← skips ##
```

**Good headig format example:**
```markdown
# Title

## Section

### Subsection
```

---

## Lists

- Use one consistent bullet marker throughout the document: `-`, `*`, or `+`
- Prefer `-` as the default bullet marker
- Nested lists must be indented by 2 or 4 spaces consistently
- Do not mix `-`, `*`, and `+` in the same document

**Bad list format example:**
```markdown
* Item one
- Item two
+ Item three
```

**Good list format example:**
```markdown
- Item one
- Item two
- Item three
```

---

## Spacing

- No more than one consecutive blank line between sections
- No trailing spaces at the end of lines (use `\` for intentional line breaks if needed)
- One blank line before and after code blocks, blockquotes, and lists

---

## What This Skill Does Not Fix

- **Content**: wording, tone, clarity, or meaning are out of scope
- **HTML blocks**: flagged but not modified
- **Complex nested lists**: flagged if inconsistent, but deep nesting requires manual review
