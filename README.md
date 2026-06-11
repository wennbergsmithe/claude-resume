# Resume Generator

Claude Code project for generating tailored resumes and cover letters from a job description.

---

## Files

| File | Purpose |
|------|---------|
| `elijah_overall_career_context.md` | Full career history across all roles — the source of truth for resume structure, metrics, positioning notes, and cover letter style rules |
| `finch_role_context.md` | Deep-dive context for the Finch role — granular skills inventory, provider knowledge table, and resume-ready accomplishment statements to pull from when targeting relevant JDs |
| `.claude/commands/resume.md` | The `/resume` skill definition |
| `output/` | Generated resumes and cover letters (created on first run) |

---

## Usage

Open this directory in Claude Code, then run:

```
/resume <paste full job description here>
```

The skill will:
1. Read both context files
2. Analyze the JD for role type, domain, seniority, and required skills
3. Generate a tailored resume and cover letter
4. Write them to `output/resume_<company>.docx` and `output/coverletter_<company>.docx`
5. Print a brief summary of what signals it prioritized and any framing tradeoffs

---

## Updating context

- **New role or project:** Add to `elijah_overall_career_context.md` under the Experience or Projects section
- **New Finch accomplishment:** Add to the Resume-Ready Accomplishment Statements section in `finch_role_context.md` under the most relevant subsection
- **New Finch skill or provider knowledge:** Add to the Skills Inventory or provider table in `finch_role_context.md`
- **Positioning guidance** (how to frame a gap, a new role type, a career pivot): Add to the Tone & Positioning Notes section in `elijah_overall_career_context.md`
- **New metric:** Add to both the relevant role section and the Accomplishments Quick Reference table in `elijah_overall_career_context.md`
