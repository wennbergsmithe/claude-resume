# Elijah Wennberg-Smith — Career Context for Resume & Cover Letter Generation

## Contact
- Email: eli@vt.dog
- Phone: (802) 522-6959
- LinkedIn: linkedin.com/in/eli-w-757117140
- GitHub: github.com/wennbergsmithe

---

## Summary Profile
Technical Support & Developer Success Engineer with 5+ years bridging software engineering and customer-facing roles. Core strengths: deep API debugging including code-level adapter analysis and direct production code contributions, authentication and identity flows, cross-functional incident coordination, and AI-powered tooling. Specializes in payroll/HR API integrations with working knowledge across 20+ payroll providers. Comfortable reading and contributing to TypeScript source code, running investigative SQL queries, and translating complex backend behavior to non-technical audiences within the same ticket thread.

---

## Experience

### Finch, Inc. — Technical Support Engineer
**Jan 2025 – Present | San Francisco, CA**

Finch is an employment data API company with 200+ third-party payroll provider integrations.

**Technical work:**
- Debugs API issues end-to-end: traces requests through Datadog by request ID and job ID, runs investigative SQL via Metabase, and reads TypeScript adapter source directly — resolves the majority of issues without filing engineering tickets
- Contributes production code: authors and merges GitHub PRs to fix adapter-level data mapping bugs, bridging the gap between support and engineering
- Deep expertise in Finch's benefits and deductions API lifecycle: benefit ID semantics, enrollment job processing, 401(k)/Section 125 benefit type modeling, and deduction constraint debugging across 20+ providers
- Manages authentication and connection lifecycle: executes auth fallback procedures end-to-end, handles OAuth token issues and passkey/MFA conflicts, provisions ISU accounts, and manages multi-entity connection architectures
- Investigates data integrity issues across Finch's full pipeline: missing employees, stale cache, incorrect field mappings, sync timing gaps, and silent adapter failures
- Monitors and manages async job infrastructure: manually triggers sync and enrollment jobs, monitors execution in Datadog, and advises customers on webhook event architecture and delivery behavior
- Coordinates cross-functional escalations to Integrations, Platform, Connections, and Data Engineering teams and Product Ops — routes precisely, manages communication across all stakeholders, and drives through to resolution
- Applies working knowledge of 20+ payroll and HR providers to distinguish Finch-side bugs from provider-side errors and customer configuration mistakes before escalating
- Built and deployed **Pylon Command Center** (see Projects)

**Client-facing work:**
- Closed 1,000+ tickets with a 99% CSAT score and consistent SLA adherence
- Handles both technical and non-technical contacts with appropriate depth within the same thread — explains adapter behavior to developers and plain-language outcomes to HR admins and payroll accountants
- Takes full accountability for platform-caused issues (e.g., account lockouts triggered by Finch's auth process) and delivers apology plus concrete recovery path in the same response
- Led a high-priority client enablement engagement:
  - Audited the client's full support ticket history
  - Identified root-cause gaps in their understanding of Finch's integration model
  - Built a remediation plan with their implementation engineer
  - Wrote custom reference documentation for ongoing use
  - Ran multiple hands-on teaching sessions to rebuild their technical foundation
  - **Result: 93% reduction in support volume (30 → 2 tickets/week)**

---

### FanRally, Inc. — Software Engineer
**Aug 2022 – Aug 2024 | Pleasanton, CA**

FanRally was a mobile-first fan engagement platform. Elijah was the backend engineer building Spring Boot APIs consumed directly by the mobile UI.

**Key contributions:**
- Built a bulk task processing system to asynchronously handle large jobs (file processing, data ingestion) on a dedicated batch server — decoupled high-volume workloads from the primary API to maintain platform responsiveness
- Built a real-time SMS communication service via Twilio for personalized customer messaging and product promotions — drove a 10% increase in conversion when utilized; implemented FCC-compliant delivery and both SMS-based and email-based 2FA flows
- Built a phone number validation service for identity verification at account creation
- Implemented a dynamic fee service for charging custom fees and taxes on platform transactions, generating incremental revenue for the company and clients; required deep work on the ledger system with domain knowledge of double-entry accounting
- Managed a self-hosted Metabase instance and built BI dashboards for the GTM team to support data-informed business decisions
- Built and owned the RESTful APIs consumed directly by the mobile web UI; worked closely with the front-end team on SDK integration patterns and mobile environment constraints
- Delivered on-call engineering support, reducing downtime by 30% through rapid triage and escalation management

**Mobile context:** Mobile web (Vue.js UI), not native iOS/Android. Backend APIs fed mobile UI directly. Familiar with mobile-oriented development constraints but no Xcode or Android Studio experience.

---

### Human Interest, Inc. — Support Engineer
**May 2021 – Jul 2022 | San Francisco, CA**

Human Interest is a 401(k) retirement platform serving small and medium businesses. Eli was embedded on the engineering team in a Support Engineer role — not a customer-facing position. He received tier 3 escalations from the customer support team and resolved them through direct code changes, tooling, and production data operations. No customer communication; pure engineering work driven by escalation intake.

**Escalation resolution:**
- Received and resolved 500+ tier 3 engineering escalations from the customer support team involving the core recordkeeping API — the financial ledger infrastructure underpinning every customer's retirement plan
- Maintained a 98% SLA adherence rate across the full escalation queue
- Each escalation required independent investigation: diagnosing the root cause in the ledger system, determining the correct code or data fix, and implementing it safely against production without introducing new inconsistencies
- Developed a repeatable, documented process for safely executing fixes against live production API endpoints and production data — a critical discipline in a financial platform where incorrect ledger mutations have direct consequences for customers' retirement balances

**Tooling & automation:**
- Designed and deployed custom internal tooling in TypeScript and PostgreSQL to identify and resolve ledger system inconsistencies — cut escalation resolution time by 80%, transforming what had been manual, hours-long investigations into a structured, repeatable engineering workflow
- Built additional automated tooling to handle classes of recurring escalations without manual intervention, saving an average of 10 hours per sprint and increasing the team's effective engineering bandwidth by 15%
- Tooling required deep understanding of the ledger data model: how transactions were recorded, how inconsistencies arose, and how to resolve them safely without violating double-entry constraints or corrupting downstream balance calculations

**Cross-functional collaboration:**
- Collaborated with product and engineering teams to identify patterns across escalations and surface them as product-level issues — contributed to a 20% reduction in repeat incidents by translating escalation volume into actionable engineering and product work
- Drafted technical design documents to formalize proposed solutions before implementation, ensuring alignment with engineering on approach and edge case handling
- Sat at the boundary between the support team (source of escalations) and the engineering team (owner of the system) — developed the discipline of translating operational problems into precise technical solutions that carried forward through every subsequent role

---

### Ivy Computer, Inc. — Full Stack Developer Intern
**Aug 2019 – Aug 2020**

Ivy Computer is a software company building business management systems oriented toward the trash hauling industry. This was Eli's first professional software engineering role, taken during his final year at RPI, and his first exposure to production codebases, client-facing software, and a full Agile team environment.

**Technical work:**
- Developed a bookkeeping system in Visual Basic — responsible for the full feature lifecycle from requirements through implementation and testing
- Took on a significant UI modernization challenge: translated the late-1990s Visual Basic 6 interface paradigm (MDI windows, legacy control layouts, dated visual patterns) into a modern, intuitive UI while working within the constraints of the VB6 environment and without breaking existing functionality
- Designed and optimized relational database schemas in MySQL to store and process large datasets — work included normalization, indexing strategy, and query optimization for performance at scale
- Gained early domain knowledge in bookkeeping and accounting workflows by building software directly in that domain

**Process & collaboration:**
- Operated within a full Agile/Scrum development cycle: daily standups to communicate progress and blockers, weekly sprint planning to scope and estimate upcoming work, sprint reviews to demo completed features, and retrospectives to assess team process and improve velocity
- First experience working in a professional team environment with structured development processes — established the Agile habits that carried forward through every subsequent role

---

### Blackback Pub, LLC — Line Cook
**May 2017 – Dec 2019**

Blackback Pub is a small, high-volume restaurant in Vermont. Eli worked here concurrently with his undergraduate studies at RPI — this was his primary work experience through most of college and the environment where he first developed leadership, prioritization, and composure under pressure.

**Key experience:**
- Worked directly alongside the head chef in a small, fast-paced kitchen — learned craft, accountability, and high standards in an environment with no tolerance for mistakes or delays
- Managed a continuous backlog of incoming orders under time pressure, making real-time prioritization decisions to balance table timing, dish complexity, and throughput — a direct analogue to the queue and escalation management skills applied throughout his engineering career
- Supervised a small team of prep cooks and dishwashers: delegated tasks, held team members to the kitchen's standards, and maintained quality and pace during high-volume service periods
- Developed composure and consistency in a high-stress, fast-feedback environment — a trait that carries directly into incident response, live troubleshooting, and managing escalating customer situations in technical roles

---

## Projects

### Pylon Command Center
**2025 – Present | Claude API, Pylon API, Claude Code, Node.js**

Internal AI triage tool built and deployed for the full Finch support team. Runs as a webapp on team members' local machines.

- Continuously re-analyzes open tickets, scoring priority based on customer tone and escalation temperature
- Pulls live codebase context via Claude Code to guide engineers toward faster resolutions
- **Reduced morning ramp time from 30 minutes to under 2** (engineers previously spent ~30 min reading ~30 open tickets to assess priority at start of day)
- Handles tier 1 ticket responses with **93% accuracy**
- Self-corrects based on engineer feedback when it gets one wrong
- Interacts with Claude API and Pylon API

---

### Spin Puppy
**2024 | Spotify API, Node.js, PostgreSQL, React, D3.js**

Personal full-stack Spotify analytics dashboard.

- Ingests listening history via the Spotify API with OAuth authentication
- Stores data in PostgreSQL
- Surfaces genre trends and listening patterns through interactive D3.js visualizations
- Demonstrates genuine interest in music data and streaming analytics
- Relevant for music industry roles (e.g. Chartmetric)

---

## Education
**B.S. Computer Science — Rensselaer Polytechnic Institute**
Class of 2020

---

## Skills

### Payroll/HR API Domain
ADP Run, ADP WFN, QuickBooks Online, Gusto, Paychex Flex, Justworks, Workday, UKG, Rippling, Paylocity, HiBob, Sequoia One (PrismHR), Paycor, and 10+ others; 401(k)/benefits lifecycle, enrollment job architecture, auth fallback procedures, multi-entity connection management

### Identity & Auth
OAuth, MFA implementation, API authentication, identity verification, permission modeling, payroll provider auth flow debugging, ISU provisioning, passkey/TOTP conflict resolution

### Languages & Frameworks
Java, JavaScript, TypeScript, Python, SQL, Spring Boot, Node.js, Vue.js, React, Express.js

### Web & API
RESTful APIs, HTTP, SSL/TLS, JSON, DOM, Browser Developer Tools, Single Page Applications

### Databases
PostgreSQL, MySQL

### Domain Knowledge
- **Fintech & Ledger:** Double-entry accounting, ledger system design, transaction fee modeling, reconciliation, retirement plan recordkeeping (401(k) administration)
- **Benefits & Payroll:** 401(k) mechanics (pretax vs. Roth, IRS annual limits, catch-up contributions, deduction frequencies), Section 125 / POP benefits, benefit enrollment lifecycle, deduction processing, payroll data models
- **Compliance & Security:** SOC2 Type II posture, data flow liability, credential encryption, OAuth consent models, PII/SSN handling obligations, FCC-compliant SMS communications
- **Async & Batch Systems:** Bulk task processing, job queue architecture, batch server design, async data ingestion pipelines, webhook event delivery and retry behavior
- **BI & Analytics:** Dashboard design for GTM and business stakeholders, self-hosted Metabase administration, translating business questions into SQL-backed reports

### Tools & Platforms
AWS, Git, Docker, DataDog, Postman, Retool, Metabase (self-hosted), Sigma, Twilio

### AI & Automation
Claude Code, LLM prompt engineering, custom AI application development, workflow automation

---

## Tone & Positioning Notes

- **Hybrid identity:** Always position as someone who bridges engineering and support — not purely one or the other. The ability to draft PRs, build tooling, and contribute production code while owning client relationships is the core differentiator.
- **Non-technical communication:** Strong track record explaining API concepts, auth flows, and data syncs to non-technical audiences (HR, payroll admins, accountants). Always include a concrete example when possible.
- **AI tooling:** Pylon Command Center is the flagship example. Use it to address any job requirement around AI-powered workflows, internal tooling, or automation culture.
- **Music industry:** Spin Puppy is the hook for music/entertainment roles. Frame it as deliberate domain investment, not just a hobby project.
- **Mobile gap:** No native iOS/Android experience. FanRally was mobile web (Vue.js) with Spring Boot backend APIs feeding the mobile UI. Frame as mobile-oriented backend and API work. Do not lead with the gap — address it directly only if the role explicitly requires native mobile and it's worth acknowledging.
- **Fraud/identity:** MFA system and phone validation at FanRally, plus payroll provider OAuth debugging at Finch, are the relevant hooks for fraud/identity/security roles.
- **Cover letter style:** No em dashes. No double spaces. Justified alignment. Honest and direct tone — address gaps head-on when relevant but don't apologize preemptively. Under 400 words.

---

## Accomplishments Quick Reference

| Metric | Context |
|--------|---------|
| 99% CSAT | 1,000+ tickets at Finch |
| 93% support volume reduction | Client enablement engagement at Finch |
| 93% tier 1 accuracy | Pylon Command Center |
| 30 min → under 2 min | Morning ramp time, Pylon Command Center |
| 50% faster resolution | Engineering escalation time, Finch |
| 80% faster resolution | Escalation tooling at Human Interest |
| 98% SLA adherence | 500+ tier 3 engineering escalations at Human Interest |
| 10 hrs saved per sprint | Automated escalation tooling at Human Interest |
| 15% bandwidth increase | Automation impact on Human Interest support team |
| 20% fewer repeat incidents | Cross-functional product collaboration at Human Interest |
| 30% downtime reduction | On-call support at FanRally |
| 10% conversion increase | SMS communication service at FanRally |
