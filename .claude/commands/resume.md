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

**Structure:**
- Contact block (from career context file)
- 2-3 sentence summary tailored to this specific JD — open with the most relevant identity signal, close with the unique value prop
- Experience section — include all roles, but adjust bullet depth and framing per role based on JD relevance:
  - Prioritize roles and bullets that map directly to JD requirements
  - For the Finch role: pull the 3-5 most JD-relevant accomplishment statements from `finch_role_context.md` (Resume-Ready Accomplishment Statements section) rather than using the generic holistic bullets from the overall career context
  - De-emphasize or compress roles with lower relevance (e.g. Blackback Pub, Ivy Computer for senior engineering roles)
- Projects — include Pylon Command Center for any role touching AI, automation, tooling, or developer workflows; include Spin Puppy only for music/entertainment industry roles
- Skills — reorder and emphasize skill categories that map directly to JD keywords; drop or compress categories with no JD relevance
- Education — always include, always last

**Framing rules:**
- Engineering-adjacent or technical roles: lead with code-level debugging depth, PR authorship, TypeScript/SQL, adapter analysis
- GTM-adjacent roles (customer success, solutions, developer relations): lead with customer impact metrics, enablement engagement, and cross-functional coordination
- Fintech/payments/ledger roles: surface double-entry accounting, fee service, ledger tooling, and Human Interest domain context prominently
- Identity/auth/fraud roles: surface MFA implementation, phone validation, OAuth debugging, ISU provisioning, and passkey/TOTP handling
- If the JD has a mobile gap risk: include the FanRally mobile context note
- If there is no relevant gap risk: omit the mobile context note entirely

### 4. Build the cover letter

**Structure:** 3 paragraphs, under 400 words total.
- **Paragraph 1:** What drew Eli to this specific role and company — be specific to the JD, not generic. Name something real about the company or problem space.
- **Paragraph 2:** The 2-3 most relevant experiences or accomplishments that directly address what the role requires. Pull specific numbers and outcomes. Do not just restate resume bullets — synthesize.
- **Paragraph 3:** Brief forward-looking close — what Eli would bring and why this role fits where he wants to go.

**Style rules (from career context):**
- No em dashes, even if they appear in the context files
- No double spaces
- Honest and direct tone — address gaps head-on when relevant, but do not apologize preemptively
- Do not use hollow openers like "I am excited to apply" or "I am writing to express my interest"
- Match Eli's actual voice: direct, technically confident, accountable, no hedging

### 5. Write output files

Derive a short slug from the company name (lowercase, hyphenated). Write:
- `/home/gandalf/code/resume/output/resume_<slug>.docx`
- `/home/gandalf/code/resume/output/coverletter_<slug>.docx`

Create the `output/` directory if it does not exist.

After writing, print a short summary: role title, company, the 3 key JD signals you prioritized, and any gaps or tradeoffs you made in the framing.
