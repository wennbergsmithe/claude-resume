Generate a tailored resume and cover letter for the job description provided in $ARGUMENTS.

## Process

### 1. Load context
Read both files in full before doing anything else:
- `/home/gandalf/code/resume/elijah_overall_career_context.md` — full career history, positioning notes, metrics, and cover letter style rules
- `/home/gandalf/code/resume/finch_role_context.md` — deep skills inventory and resume-ready accomplishment statements for the Finch role

### 2. Analyze the JD
Extract and note:
- **Company name** and **role title** — used for output filenames and cover letter salutation
- **Role type** — software engineering, support engineering, solutions engineering, customer success, developer relations, etc.
- **Domain** — fintech, payroll/HR, B2B SaaS, API platform, developer tools, etc.
- **Required skills** — hard technical requirements vs. nice-to-haves
- **Seniority signals** — IC vs. lead, years of experience, scope of ownership expected
- **Audience for the role** — who Eli would work with and who he would communicate with (developers, customers, internal teams, executives)

### 3. Build the resume

**Hard limits — non-negotiable:**
- Total resume length: 1.5 pages maximum. Be ruthless. Every bullet must earn its place.
- Summary: 3 sentences maximum. No more.
- Bullets per role: 3 minimum, 5 maximum. Never exceed 5 for any role.

**Structure:**
- Contact block (from career context file)
- Summary: exactly 2-3 sentences tailored to this specific JD — open with the most relevant identity signal, close with the unique value prop. No padding.
- Experience section — ALWAYS in strict reverse-chronological order (most recent first). Current order: Finch → FanRally → Human Interest → Ivy Computer → Blackback Pub. Never reorder roles, even if an older role seems more relevant to the JD
  - Prioritize roles and bullets that map directly to JD requirements
  - For the Finch role: pull the 3-5 most JD-relevant accomplishment statements from `finch_role_context.md` (Resume-Ready Accomplishment Statements section) rather than using the generic holistic bullets from the overall career context
  - If a JD names a specific company that Eli has worked with or debugged (e.g. HiBob, ADP, Gusto), surface that specific experience as the first or second bullet in the Finch section — not buried
  - Drop roles entirely if they add no signal for the specific JD. Default behavior by role:
    - **Blackback Pub:** Drop for virtually all technical roles. Only include if the JD explicitly values operations, team leadership, or non-technical background (rare)
    - **Ivy Computer:** Drop for most roles. Include only if the JD has a specific hook — legacy systems, VB/.NET, bookkeeping/accounting software, or Agile process is a stated requirement. A VB6 internship from 2019 is noise for senior engineering or payroll support roles
    - **Human Interest:** High relevance for fintech, payroll, 401(k)/benefits, or ledger-adjacent roles. Lower relevance for pure engineering roles where FanRally's backend work is more representative
    - **FanRally:** High relevance for engineering roles, auth/identity roles, and SaaS backend roles. Lower relevance for pure support or customer success roles where Finch and Human Interest are more representative
    - When in doubt: a tighter resume with 3 strong relevant roles is better than 5 roles where 2 are padding
  - Every included role must have a minimum of 3 bullet points. If a role is being compressed for relevance, find 3 bullets that still add signal — do not drop below 3. If you cannot find 3 meaningful bullets for a role, drop the role entirely rather than padding with weak bullets
- Projects — include Pylon Command Center for any role touching AI, automation, tooling, or developer workflows; include Spin Puppy only for music/entertainment industry roles
- Skills — reorder and emphasize skill categories that map directly to JD keywords; drop or suppress categories with no JD relevance. Do not surface FanRally-era accounting/ledger concepts (double-entry accounting, fee modeling) for roles where financial engineering is not relevant
- Education — always include, always last

**Bullet writing rules:**
- Every bullet starts with a strong past or present action verb (Owned, Debugged, Led, Built, Diagnosed, Reduced, Maintained, Collaborated, Translated, Identified)
- One idea per bullet — do not chain multiple thoughts with semicolons
- Maximum two lines per bullet when rendered in a standard resume font. If a bullet runs longer, split it or cut it
- Quantify outcomes where possible (%, time saved, ticket volume, etc.)
- No throat-clearing — cut filler phrases like "responsible for" or "helped to"
- **General achievements rule:** For every included role, at least 2 of the selected bullets must be highlighted general achievements of that role — strong outcomes, metrics, or scope that represent Eli's best work regardless of how closely they match the JD. Not every bullet should be chosen purely because it mirrors the JD's keywords. If a role only has 3 bullets, at least 2 of those 3 must be general achievements; the third may be JD-targeted.

**Formatting rules (apply to entire resume, not just cover letter):**
- No em dashes anywhere in the document. Use colons or restructure the sentence instead
- No double spaces

**Framing rules:**
- Engineering-adjacent or technical roles: lead with code-level debugging depth, PR authorship, TypeScript/SQL, adapter analysis
- GTM-adjacent roles (customer success, solutions, developer relations): lead with customer impact metrics, enablement engagement, and cross-functional coordination
- Fintech/payments/ledger roles: surface double-entry accounting, fee service, ledger tooling, and Human Interest domain context prominently
- Identity/auth/fraud roles: surface MFA implementation, phone validation, OAuth debugging, ISU provisioning, and passkey/TOTP handling
- Payroll-focused roles: explicitly address (1) payroll cycle urgency and time-criticality — what it means when payroll is wrong or late has direct financial consequences for employees; (2) configuration gap analysis and proactive risk identification; (3) taxes and reporting alongside benefits and deductions — not just benefits/401(k)
- If the JD has a mobile gap risk: include the FanRally mobile context note
- If there is no relevant gap risk: omit the mobile context note entirely

### 4. Build the cover letter

**Header (required at the top of every cover letter):**
```
[Eli's full name]
[email] | [phone] | [LinkedIn]

[Today's date, written as e.g. June 11, 2026]

[Company Name]
Re: [Role Title]

---

Dear Hiring Team,
```

**Structure:** 3 paragraphs, under 350 words total (not counting the header). All three paragraphs are required.

- **Paragraph 1:** Open with who Eli is and why he is a strong match for this specific role. One sentence may acknowledge the company or domain to establish context, but do not write a paragraph about the company's mission — pivot immediately to the fit. The reader should finish this paragraph thinking "this person understands what we need," not "this person is a fan of ours." Do not open with hollow phrases like "I am excited to apply" or "I am writing to express my interest."
- **Paragraph 2:** The 2-3 most relevant experiences or accomplishments that directly address what the role requires. Pull specific numbers and outcomes. Synthesize — do not just restate resume bullets. One focused paragraph; trim if it exceeds 110 words. Do not open with meta-framing like "My day-to-day at X is what this role describes" — just show the evidence.
- **Paragraph 3:** Forward-looking close — one short paragraph on what Eli would bring to this team and why this role is the right next move for him. Confident and specific. Not a generic thank-you.

**Style rules:**
- No em dashes anywhere, even if they appear in the context files. Use colons, semicolons, or restructure
- No double spaces
- The whole letter should read as a direct, confident case for fit — not enthusiasm for the company. Hiring managers can tell the difference between someone who researched them and someone who is genuinely the right candidate. Be the latter.
- Honest and direct tone — address gaps head-on when relevant, but do not apologize preemptively
- Match Eli's actual voice: direct, technically confident, accountable, no hedging
- Do not use hollow openers like "I am excited to apply" or "I am writing to express my interest"
- For payroll-focused roles: at least one sentence should acknowledge what it means when payroll is wrong or late — employees don't get paid correctly. This grounds the technical work in its human stakes.

### 5. Write output files

Derive a short slug from the company name (lowercase, hyphenated). Then:

1. Create the `output/` directory if it does not exist: `mkdir -p /home/gandalf/code/resume/output`
2. Write the resume content to `/home/gandalf/code/resume/output/resume_<slug>.md`
3. Write the cover letter content to `/home/gandalf/code/resume/output/coverletter_<slug>.md`
4. Convert both to .docx by running:
   ```
   python3 /home/gandalf/code/resume/tools/md_to_docx.py /home/gandalf/code/resume/output/resume_<slug>.md /home/gandalf/code/resume/output/resume_<slug>.docx
   python3 /home/gandalf/code/resume/tools/md_to_docx.py /home/gandalf/code/resume/output/coverletter_<slug>.md /home/gandalf/code/resume/output/coverletter_<slug>.docx
   ```
5. Confirm both .docx files were written successfully.

The .md files are kept as intermediates. The .docx files are the primary deliverables.

After writing, print a short summary: role title, company, the 3 key JD signals you prioritized, and any gaps or tradeoffs you made in the framing.
