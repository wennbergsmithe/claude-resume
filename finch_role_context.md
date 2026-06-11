---
name: eli-wennberg-smith-career-context
description: "Comprehensive career context file for Eli Wennberg-Smith — role, skills, accomplishments, and provider knowledge. Use this file to craft bespoke resumes and cover letters tailored to specific job descriptions."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 31f4f5a2-e872-46a8-99b7-87495dc3d2ec
---

# Eli Wennberg-Smith — Career Context File
> Use this as Claude context input when drafting tailored resumes and cover letters for a given JD.

---

## Current Role

**Technical Support Engineer (TSE) / Developer Support**  
**Company:** Finch (tryfinch.com)  
**Team:** Developer Support Engineering (DSE)  
**Stack:** Node.js/TypeScript, PostgreSQL, Redis, REST APIs, Datadog, Pylon, Linear, Slack, Metabase/SQL  

Finch is a unified API that abstracts over 200+ payroll and HR systems (ADP, Gusto, QuickBooks, Justworks, Paychex, Workday, UKG, etc.). Eli's role is the primary interface between Finch's developer/fintech customers and Finch's internal engineering/product ops teams — handling both real-time debugging and strategic customer escalation.

---

## Skills Inventory

### 1. API Debugging & Technical Investigation

- Looks up request IDs in Datadog to trace errors end-to-end through the Finch request pipeline
- Traces job IDs for async data sync and enrollment jobs to identify failure modes across Finch's job queue architecture
- Interprets HTTP error codes (404, 400, 500, 504) and maps them to root causes in adapters, provider APIs, or customer configuration
- Distinguishes between Finch-side bugs, provider-side errors, and customer configuration mistakes before escalating
- Clears S3 data caches and manually triggers fresh data sync jobs when stale cache causes missing or outdated records
- Reads TypeScript source code to explain internal behavior to customers (e.g., when/why response headers are set, how benefit IDs are generated)
- Calls provider APIs directly (Paycor, PrismHR) to validate whether missing data is a Finch mapping issue or a provider gap before escalating
- Identifies silent failure modes in browser automation adapters where jobs complete successfully but data is incorrectly populated (e.g., Sequoia One employer taxes returning 0 due to swallowed exceptions in report extraction)
- Reads regex patterns in adapter source code to identify broken URL parsing or field extraction logic that silently fails on provider HTML changes
- Investigates benefit type misclassification by tracing through Datadog logs and identifying where incorrect type assignments originate in the pipeline
- Uses AI tooling to write, validate, and interpret provider API calls during active debugging sessions
- Cross-references provider UI, Finch DB records, and API responses simultaneously to triangulate root cause without requiring engineering involvement

---

### 2. Source Code Reading & Analysis

- Reads production TypeScript/JavaScript adapter code to diagnose bugs without filing engineering tickets first
- Uses Claude/AI tooling to analyze source code behavior and write clear, customer-appropriate summaries of complex logic
- Identifies exact function paths and conditions that produce edge-case behavior in provider adapters
- Distinguishes intentional behavior from bugs when explaining issues to customers (e.g., expected empty array vs. true null data)
- Read PrismHR/Sequoia One adapter browser automation code to identify how payroll allocation reports are fetched via Puppeteer/Playwright
- Identified broken regex patterns in production adapters by reading adapter source directly, traced to HTML element ID changes in provider UI
- Authored and merged GitHub PRs to fix data mapping issues (HSA reimbursement pre-tax type mapping, ADP WFN sourceId field behavior)
- Read benefits adapter code to produce precise multi-case taxonomies of API anomalies, enabling Engineering to understand and fix bugs without additional investigation
- Identifies where errors are being swallowed vs. surfaced in adapter code, which informs prioritization of engineering fixes
- Maps specific code conditions to customer-observable behaviors for accurate, confidence-building customer communication
- Investigates feature flag implementation in source code to advise customers on exactly what behavior each flag enables or disables

---

### 3. Database & SQL

- Writes and executes SQL queries via Metabase to investigate benefit task history, connection states, enrollment records, and job run history
- Reviews DB query results (connection status, `deleted_at` flags, enrollment records, `is_active` flags) to understand system state during investigations
- Coordinates with engineers on direct DB fix SQL (UPDATE/ROLLBACK transactions) when configuration errors require data correction
- Queries `employment_view` to determine when termination dates were updated vs. when they appeared in API sync output to diagnose timing issues
- Investigates enrollment record history to identify when benefit tasks were created, completed, or failed and whether deductions were submitted to providers
- Queries connection account tables to identify parent/child connection relationships and surface misconfigured or orphaned records
- Uses Metabase links to share query context with team leads and engineers for collaborative investigations
- Investigates sync job history tables to identify job completion timestamps and success/failure states that aren't surfaced in customer-facing status
- Cross-references employee IDs across tables (Finch employee IDs vs. provider IDs) to trace data provenance and identify mapping errors
- Diagnoses caching issues by comparing DB record timestamps against API response data to confirm whether cache invalidation has occurred
- Investigates connection account records to identify misattributed accountant seats (wrong accountant linked to connection) requiring Product Ops correction

---

### 4. Benefits / Deductions API Domain Expertise

- Deep knowledge of Finch's full benefits/deductions API lifecycle: create-deduction, enroll-individuals, unenroll-individuals, get-enrolled-individuals
- Understands benefit ID generation semantics: seeded from provider natural IDs → stable across connection teardown/recreation (does not change on reconnect)
- Debugs 404 unenrollment errors, format errors, reserved character errors, description length limits, and other provider-imposed constraints not documented in Finch's API reference
- Understands 401(k) mechanics: pretax vs. Roth, catch-up contributions, IRS annual cutoffs, deduction frequencies, and how they map to Finch's benefit type enum
- Explains enrollment lifecycle: "Saved for Later" vs. pending statuses, job-based enrollment processing, and timing implications for first payroll deductions
- Understands ADP WFN's 4 configurable sourceId fields (AOID, positionId, employeeId, fileNumber) and how each is configured per-connection via feature flags
- Explains Finch's Rules API for marking pay statement earnings as 401(k)-eligible when the payroll provider doesn't surface eligibility data natively in its API
- Diagnoses POP (Section 125) benefit type misclassification in Paychex Flex and educates customers on naming conventions required for correct auto-classification (benefit name must begin with "S125 Medical")
- Investigates discrepancies between enrollment status (enrolled in provider) and deduction appearance (missing from pay statements) — distinguishes Finch mapping issues from provider-side processing delays
- Identified and fixed HSA reimbursement pre-tax flag miscategorization causing incorrect Box 1 calculations by authoring and merging PR #21972
- Explains benefit product tier gating and coordinates with CSMs/Account Managers to verify customer plan includes required products before enabling benefit features
- Guides customers through the correct `GET /employer/benefits` → `GET /employer/benefits/{id}/enrolled` workflow to avoid stale benefit IDs causing timeout errors on large enrollment sets

---

### 5. Authentication & Connection Management

- Executes auth fallback procedures end-to-end: identifies when automated auth fails, provisions Finch accountant seats, coordinates with Product Ops to link accountant to the connection
- Handles passkey/MFA conflicts — recognizes passkey-related auth failures from Datadog logs and redirects customers to auth fallback flow
- Manages all connection states: Connected, Disconnected, On Hold, Reauth — explains to customers what each state means and what action is required
- Understands OAuth token revocation, token rotation, and when customers inadvertently disconnect tokens by revoking them in the provider's third-party app settings
- Navigates multi-entity connection architecture (parent connection + child entity connections) when troubleshooting cross-entity data issues
- Recovers from missing-invite scenarios — used "forgot password" flow to recover accountant username when original invite email was never delivered
- Identifies connection record corruption (wrong accountant attached to connection) and coordinates correction with Product Ops
- Manages ISU (Integration Service User) provisioning across multiple provider types: ADP WFN, QuickBooks Online, Paychex Flex, Square, Paylocity
- Handles QBO MFA disambiguation: distinguishes TOTP via authenticator app, email OTP, and passkey-based flows; escalates to Engineering when TOTP fails for non-standard account configurations
- Identifies when a connection should be reattempted with automated auth vs. when permanent auth fallback is necessary based on provider error patterns
- Handles duplicate invite conflicts (multiple accountant invites from different dates or email addresses) and identifies which credential set is active
- Coordinates provider-side credential resets when Finch's automated auth process accidentally locks an employer account, taking direct accountability and coordinating recovery

---

### 6. Payroll Provider Domain Knowledge

Working knowledge across a wide range of payroll/HR providers:

| Provider | Areas of Expertise |
|---|---|
| **ADP Run** | MFA/passkey errors, deduction character limits, EIN mismatch, reserved character errors, census sync failures, auth fallback, multi-entity connections |
| **ADP Workforce Now (WFN)** | sourceId field configuration (AOID/positionId/employeeId/fileNumber), auth fallback, feature flag scoping, multi-position employee tracking |
| **ADP Total Source** | Company code configuration, WFN migration path, accountant linking process, multi-entity setup coordination |
| **QuickBooks Online Payroll** | Passkey/MFA failures, auth fallback, account object spec, missing employee investigation, post-fallback connection configuration |
| **Justworks** | Roth 401(k)/pretax deduction disambiguation, P0 escalation coordination |
| **Paychex Flex** | POP Section 125 benefit naming conventions, deduction limits and priority ordering, duplicate directory validation errors |
| **Gusto** | Webhook sync, data filtering, connection management |
| **BambooHR** | SSO-enforced connection workarounds |
| **UKG Ready** | International employee currency data issues |
| **UKG Pro** | Deduction code setup, data integrity investigation |
| **HiBob** | Employment type mapping (Bob "Permanent" → Finch "employee"), S3 cache clearing, reauthentication issues |
| **Workday** | Cost center org vs. supervisory org mapping, custom fields via `custom_fields` array, reauth impact, providerManagerId field population |
| **Rippling** | Income field documentation |
| **Ceridian Dayforce** | Permission scope compliance |
| **Deel** | Payroll item mapping |
| **Square** | Connection sync error investigation |
| **Paylocity** | ISU setup coordination, multi-team escalation |
| **Paycom** | Auth fallback activation |
| **SurePayroll** | Email conflict workaround |
| **Sequoia One (PrismHR)** | Browser automation employer tax extraction, payroll allocation report parsing, HTML element ID regression debugging |
| **Paycor** | Employee list vs. direct-lookup discrepancy, multi-legal entity investigation, API endpoint-level debugging |
| **Criterion HCM (Sage HCM)** | Assisted beta provider (manual data upload), organization endpoints scope, customer expectation setting for beta features |

---

### 7. Customer Communication

- Handles both technical and non-technical contacts with appropriate register and tone within the same ticket thread
- Manages frustrated and escalating customers with empathy and clear timelines even when root cause is unresolved
- Translates complex internal technical findings (code behavior, DB state, adapter bugs, regex failures) into plain-language explanations for non-developer stakeholders
- Writes concise "still investigating" status updates proactively during multi-day investigations so customers never wonder about ticket status
- Escalates to provider engineering, tracks through to resolution, and relays updates back to customers without requiring customers to follow up
- Takes direct ownership of problems caused by Finch — does not deflect blame to provider or customer configuration
- Proactively offers live troubleshooting calls when async back-and-forth is becoming inefficient (recognizes the inflection point and proposes a call to unblock faster)
- Explains the feature request process honestly — submits requests to Linear, communicates the submission, and sets clear expectations that timelines cannot be guaranteed
- Adapts technical depth for each audience: API call details for developers, plain-language outcomes for HR admins, compliance framing for security teams
- Manages multi-stakeholder threads (CSMs, developers, HR admins, plan sponsors, retirement administrators) within a single ticket without losing thread context
- Explains Finch platform constraints diplomatically — why partial data syncs aren't supported, why certain fields aren't in the standardized data model, why provider-specific fields require custom solutions
- Produces structured external-facing documentation (security FAQs, integration requirement explanations, provider setup guides) that enables customer decisions and reduces back-and-forth

---

### 8. Cross-Functional Escalation & Coordination

- Creates Linear tickets with precise technical context (provider, error code, root cause hypothesis, customer impact, ask) for Engineering teams
- Submits escalation requests to Product Operations for auth fallback setup, accountant seat provisioning, and connection linking
- Coordinates simultaneously with Connections Engineering, Integrations Engineering, Data Engineering, and Platform Engineering on multi-team issues
- Escalates to third-party payroll provider support teams when bugs or limitations are confirmed to be on the provider side
- Bridges customer-facing Pylon tickets with internal Slack threads and Linear tickets, maintaining one consistent source of truth
- Uses structured TSE escalation templates (Priority, Company, Provider, Error Code, Ask) to minimize friction for downstream ops teams
- Raises Linear ticket priority dynamically as customer urgency increases mid-investigation rather than waiting until initial assessment is complete
- Stores and routes provider credentials securely via 1Password to Product Ops team to enable accountant provisioning without exposing credentials in chat
- Coordinates handoffs to CSMs when issues cross into commercial territory (feature gating, account tier limitations, contract questions)
- Routes security and responsible disclosure inquiries to internal security channels using appropriate triage protocols
- Identifies whether a resolution requires a code change, a configuration change, or an ops action — routes to the correct team rather than defaulting to blanket escalation
- Manages parallel escalations across multiple active tickets — drives customer communication while simultaneously running internal resolution tracks across different teams

---

### 9. Multi-Entity & Complex Connection Architecture

- Manages multi-entity ADP Run connections where multiple EINs operate under one parent connection
- Understands parent/child connection account structure in Finch's DB and diagnoses discrepancies between what customers expect and what records show
- Coordinates sync scheduling alignment across entities to prevent data splits across market boundaries for financial services customers
- Investigates token/connection state discrepancies across multi-entity setups where some entities are connected and others are in error state
- Identifies and resolves company code configuration for ADP WFN multi-entity setups (distinguishes `selectedCompanyCodes` vs. `companyCodes` behavior)
- Distinguishes `multi_connection_account` records from `connection_account` records when diagnosing connection-level issues in DB
- Manages ADP Total Source → WFN migration: company code extraction, connection type conversion, accountant linking to new connection type
- Understands feature flag scope differences between connection-level and client-level configurations and advises when each scope is appropriate
- Investigates why `/introspect` returns different connection IDs than customers expect when multiple active connections exist for the same account
- Coordinates with customers to confirm which connection ID is active in their system vs. in Finch's backend when connection IDs diverge after migration or reconnection

---

### 10. Rate Limiting & Infrastructure

- Reads and interprets per-endpoint rate limit configuration in TypeScript middleware to explain exact limits to customers
- Assesses when customer-requested rate bumps require a code change vs. a configuration flag change to minimize turnaround time
- Coordinates emergency rate limit PRs with engineering and legal/commercial approval when enterprise customers have urgent volume spikes
- Uses Datadog for request volume analysis to verify whether a customer is actually hitting rate limits vs. experiencing a different failure mode
- Advises on webhook event architecture and expected event frequency (e.g., `job.data_sync_all.completed` fires once per daily sync per connection)
- Distinguishes between assisted-connection and automated-connection webhook behavior and how each affects event delivery timing
- Identifies 504 timeout root causes: live provider API latency vs. connection closure before response delivery vs. Finch-side timeouts
- Uses request IDs from response headers to trace specific API calls through Datadog log streams to pinpoint where failures occur in the request path
- Identifies provider API instability patterns from repeated sync failures across multiple customers on the same provider simultaneously
- Understands Finch's internal job queue architecture: difference between manually triggered jobs vs. scheduled daily syncs, and how to monitor both
- Explains request retry strategies and backoff patterns to customers building resilient integrations against Finch's API

---

### 11. Security & Compliance

- Handles responsible disclosure inquiries by routing to internal security team using appropriate triage protocol
- Explains credential storage, encryption practices, and SOC2 Type II compliance posture clearly to security-reviewing customers
- Understands data flow liability (employer → Finch → processor chain) and explains it in terms of customer data contracts
- Navigates terms of service questions for credential-based integrations where customers have concerns about Finch holding employer credentials
- Produces security FAQs for customer security review teams covering OAuth flows, credential-based flows, SOC2 attestation, and data retention policies
- Explains consent and data access model to employers connecting their accounts — what Finch accesses, why, and for how long
- Manages sensitive credential handling securely throughout investigation processes (1Password vault routing, encrypted communication channels)
- Explains why Finch requires full dataset access and cannot scope connections to partial employee populations or specific pay groups
- Understands privacy implications of SSN/PII field access across different connection types and explains customer obligations when consuming that data
- Provides SOC2 Type II documentation and compliance documentation on request and interprets posture for security-conscious enterprise customers
- Investigates customer concerns about whether Finch's activity could trigger provider security alerts (login from new IP, suspicious access patterns)

---

### 12. Data Integrity Investigation

- Diagnoses missing employee records: distinguishes provider-side omission, Finch sync failure, and customer filter logic error
- Investigates masked SSN propagation bugs across employee records that affect downstream payroll processor workflows
- Identifies compensation data nulls when provider has no pay data configured for a specific employee type or pay frequency
- Investigates currency misattribution across international employee records in multi-country deployments
- Cross-references provider UI data, Finch DB records, and API response payloads simultaneously to triangulate data discrepancies
- Investigates employee active/inactive status inconsistencies caused by position transitions (terminated from one ADP position but active in another = `is_active: true` is correct)
- Diagnoses rehire date gaps: employees appearing in direct single-lookup responses but absent from list-endpoint responses due to entity-routing behavior in Paycor
- Distinguishes stale cached data from actual provider-side changes when data appears missing or outdated after a known employer action
- Investigates employer tax data returning as zero due to silent failures in PrismHR browser automation where report download fails but job status shows success
- Compares pay statement deduction amounts against expected 401(k) contribution percentages to verify whether enrollment is being applied by the provider
- Diagnoses HSA Box 1 discrepancies by tracing the pre-tax classification flag across the earnings processing pipeline
- Identifies termination date propagation failures where data is present in DB but not appearing in file exports due to cache invalidation timing issues

---

### 13. Webhook & Async Job Architecture

- Explains webhook event architecture to customers: event types, payload structure, delivery guarantees, and retry behavior
- Investigates why webhooks are not firing after employer data changes — distinguishes connection state issues from event filter configuration from job-not-running
- Understands Finch's internal job system: sync jobs, enrollment jobs, benefit tasks, and how each maps to customer-facing webhook events
- Coordinates manual job triggers when automated daily sync stalls or fails and customers need fresh data before next scheduled run
- Explains `job.data_sync_all.completed` fires once per daily sync per connection — sets accurate customer expectations on frequency and delivery window
- Confirms that `payment.created/deleted/updated` webhook events fire for both assisted and automated connections to clarify customer architecture decisions
- Understands the distinction between real-time event triggers and scheduled daily sync completions when advising on integration event-driven architectures
- Monitors job execution after manually triggering to confirm successful data pull and validate that API returns fresh data before informing customer
- Investigates why enrollment jobs return "already enrolled" status when deductions aren't appearing in pay statements — identifies provider-side vs. Finch-side processing gap
- Coordinates with Product Ops to queue and monitor enrollment job batches when customers submit bulk deduction requests across large employee populations
- Explains how async job failures surface in Datadog vs. how they're reflected in connection status to help customers build appropriate alerting on their end

---

## Resume-Ready Accomplishment Statements

### Client Enablement

- Led a high-priority client enablement engagement that reduced a high-volume customer's support ticket load by 93% (30 → 2 tickets/week):
  - Audited the client's full support ticket history to identify systemic patterns rather than treating issues individually
  - Diagnosed root-cause gaps in the customer's mental model of Finch's integration architecture — the source of the recurring ticket volume
  - Built a structured remediation plan in partnership with the customer's implementation engineer
  - Wrote custom reference documentation tailored to their specific integration use cases for ongoing self-service
  - Ran multiple hands-on teaching sessions to rebuild the customer's technical foundation from the ground up
  - Outcome: ticket volume collapsed from 30/week to 2/week — a 93% reduction — sustained after the engagement closed
- Authored a comprehensive security FAQ for a customer's HR admin and security review team covering SOC2 Type II posture, credential encryption, OAuth vs. credential-based flows, data flow liability, and SSN/PII handling obligations — unblocked a security-sensitive enterprise onboarding that had stalled on compliance review
- Closed 2,000+ tickets with a 99% CSAT score across a high-volume queue spanning 20+ simultaneous provider integrations — consistent SLA adherence maintained throughout
- Adapts technical depth per audience within the same ticket thread: API call-level detail and code behavior for developer contacts, plain-language outcome framing for HR admins and payroll accountants, compliance and liability framing for security teams — no separate tracks required
- Proactively recognizes when async back-and-forth is becoming a bottleneck and proposes a live troubleshooting call — facilitated same-day resolution calls with customers and Finch engineering on issues that had been stalled for days or weeks
- Proactively sends "still investigating" status updates on multi-day tickets without being asked — customers never have to follow up to find out where things stand
- Identifies when a customer interaction surfaces an undocumented platform constraint or API edge case and flags it for correction in the API reference or internal runbooks — converts one-off support findings into durable documentation that reduces future ticket volume across all customers

### Technical Debugging & Incident Response
- Resolved multi-entity QBO auth fallback failure impacting 3 simultaneous live customer connections in one business day by orchestrating cross-team fix across Product Ops, Connections Engineering, and internal DB operations
- Diagnosed and resolved a data sync failure loop (7+ failed attempts) for an ADP Run connection by identifying stale cache as root cause and manually triggering a fresh data sync
- Conducted code-level analysis of Finch's benefits enrollment API to produce a precise 3-case taxonomy of a header anomaly, enabling engineering to understand the bug and unblocking the customer's integration
- Aligned a financial services customer's multi-entity sync scheduling to prevent cross-market-close data splits by creating an engineering ticket, coordinating the DB fix, and confirming resolution within 2 hours of a CEO-level escalation
- Identified a silent failure in Finch's PrismHR/Sequoia One browser automation adapter — employer tax data was returning 0 without error due to a swallowed exception in the HTML report parser after a provider UI update incremented element IDs — escalated to engineering and confirmed fix deployment
- Diagnosed HSA reimbursement pre-tax miscategorization causing incorrect Box 1 payroll calculations; authored and merged GitHub PR to correct the type mapping in the adapter

### Benefits API Expertise
- Explained benefit ID persistence semantics to a customer who had incorrectly assumed reconnection generates new IDs, directly resolving a pattern of inadvertent mass unenrollments
- Identified that ADP Run enforces a 16-character max on 401(k) deduction descriptions (undocumented constraint) and flagged the documentation gap for correction
- Diagnosed ADP Run deduction failures caused by reserved characters in employer-configured benefit names, traced to provider-side constraints not surfaced in Finch's error messages
- Advised a retirement fintech customer on using Finch's Rules API to mark earnings as 401(k)-eligible when the payroll provider doesn't natively expose eligibility data — identified the correct product and submitted a feature request to Linear on the customer's behalf
- Diagnosed Paychex Flex POP benefit type misclassification, identified the naming convention requirement ("S125 Medical" prefix) that drives auto-classification, and documented the pattern for future TSE reference

### Customer Escalation & Communication
- Took direct accountability for a QuickBooks customer account lockout caused by Finch's auth process, delivered a clear apology, and provided a concrete recovery path within the same business day
- Authored a comprehensive security FAQ for a customer's HR admin team covering SOC2, credential encryption, OAuth vs. credential flows, and liability — enabling a security-sensitive onboarding to proceed
- Facilitated same-day live troubleshooting call with customer and Finch engineering to resolve a passkey/MFA connection failure
- Proactively offered live call after a 2-week async investigation stalled, leading to same-session resolution of a complex ADP WFN auth issue

### Cross-Functional Leadership
- Coordinated multi-team escalations (Product Ops + Connections Engineering + Data Engineering + Integrations Engineering) on complex integration tickets, managing communication across all stakeholders through to completion
- Routed responsible disclosure inquiry from external security researcher to appropriate internal security channel, maintaining appropriate triage protocol
- Bumped priority on engineering Linear ticket mid-investigation as customer urgency escalated, shortening time-to-fix on a data integrity issue affecting payroll accuracy

---

## Tools & Systems

| Tool | Usage |
|---|---|
| **Pylon** | Customer ticket management, SLA tracking, escalation routing |
| **Datadog** | Log search by request ID/job ID, error tracing, request volume analysis, adapter failure patterns |
| **Metabase / SQL** | Internal DB queries: benefit tasks, connection status, enrollment records, sync job history |
| **Linear** | Engineering ticket creation, priority management, feature request submission |
| **Slack** | Primary customer channel, internal escalation coordination |
| **1Password** | Credential management for assisted connection accounts, secure handoff to Product Ops |
| **Calendly** | Customer troubleshooting call scheduling |
| **Finch Dashboard** | Connection status, activity log review, feature flag inspection |
| **Notion** | Internal runbooks and auth fallback specs |
| **GitHub** | Source code reading (TypeScript adapters), PR authorship and review |
| **Claude / AI tooling** | Source code analysis, provider API call drafting, debugging acceleration |

---

## Soft Skills

| Skill | Description |
|---|---|
| **Empathy under pressure** | Takes full accountability for platform-caused issues; apologizes directly without deflecting blame to provider or customer |
| **Translating technical complexity** | Explains API behavior, code internals, and adapter logic clearly to both developers and non-technical stakeholders within the same ticket |
| **Composure with escalation** | Maintains professionalism under repeated follow-ups, high-pressure multi-week investigations, and frustrated customers at risk of churning |
| **Proactive communication** | Sends "still investigating" updates on multi-day tickets without being asked — customers never have to wonder about ticket status |
| **End-to-end ownership** | Follows through from initial investigation all the way to customer confirmation of resolution — does not close tickets until customer confirms success |
| **Collaborative instinct** | Proactively involves teammates and offers live troubleshooting calls when async communication is becoming a bottleneck |
| **Accountability without defensiveness** | Openly acknowledges when Finch's processes caused customer disruption, owns the recovery plan, and communicates clearly rather than minimizing the impact |
| **Efficient escalation judgment** | Knows when to keep investigating vs. escalate vs. offer a workaround — does not default to "file a ticket" without first completing root cause analysis |
| **Diplomatic boundary-setting** | Communicates product limitations and feature request uncertainty clearly and honestly without damaging customer relationships or overpromising timelines |
| **Multi-stakeholder coordination** | Manages simultaneous communication threads with CSMs, developers, HR admins, plan administrators, and engineering — all within a single ticket — without losing context |
| **Documentation instinct** | Recognizes when a customer interaction surfaces an undocumented constraint or gap, and proactively flags it for correction in internal docs or the API reference |
| **Honest about uncertainty** | Communicates "I don't know yet, but here's what I'm actively investigating" rather than making premature assumptions or going silent until a full answer is available |

---

## Quantifiable Indicators

- **Ticket volume**: High-volume queue (100+ active tickets) spanning multiple simultaneous provider integrations
- **Providers supported**: 200+ payroll/HR integrations in Finch's platform
- **Account tier**: DSE Sprint Priority Account designation on high-value enterprise accounts
- **Cross-team coordination**: Regular coordination with Integrations Engineering, Platform Engineering, Connections Engineering, Data Engineering, and Product Operations
- **Client enablement**: 93% reduction in support volume (30 → 2 tickets/week) for a high-volume customer following a structured enablement engagement
- **CSAT**: High CSAT request rate on resolved tickets
- **SLA management**: Actively monitors and manages 2-day response SLA across full queue
- **Code contributions**: Authored and merged multiple GitHub PRs fixing adapter-level data mapping bugs

---

## Key Differentiators (for Cover Letter Use)

1. **Rare combination of customer empathy + deep backend debugging** — can read TypeScript source, trace adapter regex, run SQL queries, and write a clear plain-language explanation for a non-technical customer in the same ticket thread
2. **Broad provider encyclopedia** — working knowledge of authentication patterns, deduction rules, rate limits, and edge cases across many payroll systems within a 200+ integration platform
3. **Owns issues end-to-end** — doesn't just "file a ticket and move on"; tracks Engineering resolutions, relays updates, confirms resolution with customer, and flags documentation gaps
4. **Comfortable in deep ambiguity** — regularly handles cases where the bug is unclear, the provider is the problem, the root cause spans multiple systems, or the adapter fails silently with no error surfaced
5. **Strong technical writer** — produces clear, precise explanations of complex API behavior (code paths, header semantics, benefit ID design, regex patterns) that serve both customer-facing and internal documentation purposes
6. **Code contributor, not just code reader** — escalates by writing PRs, not just by filing tickets; bridges the gap between TSE and engineering

---

## Sample Tone & Voice

> "Hey Arya, glad we are getting to the bottom of this. To answer your questions, yes it is expected that the benefit ID would stay the same... This is by design to maintain a consistent state across potentially multiple reconnections."

> "We sincerely apologize for this, based on our investigation, the account lockout appears to have been related to our failed authentication session, and we take full responsibility for the disruption this has caused."

> "After digging in, the missing header is a known issue with the current implementation. The way things are built today, we're unable to distinguish between two states when there are no enrollments... Our engineering team is aware and looking into how to address it, but we don't have a concrete plan or timeline to share yet."

> "I think it would be best if we schedule a call to troubleshoot this together, would you be available for a quick zoom session in the coming days?"

> "To clarify — the employer taxes showing as 0 wasn't a configuration issue on your end. Our adapter was silently failing to parse the payroll report due to a provider UI change. I've escalated this to engineering and confirmed the fix has been deployed."

---

## Instructions for Claude When Using This File

When generating a resume or cover letter for Eli, use the following process:
1. Read the target JD carefully for: required skills, seniority signals, domain (fintech/API/B2B SaaS/platform), team type (support/engineering/customer success/solutions)
2. Match JD keywords to the skills sections above — prioritize the 3-5 most relevant skill categories
3. Pull 2-4 accomplishment statements from the "Resume-Ready" section that map most directly to JD requirements
4. Use the "Key Differentiators" section to craft the cover letter's unique value proposition
5. Use Eli's actual voice and tone from the "Sample Tone & Voice" section if the cover letter should feel personal/authentic
6. Adjust technical depth based on JD audience: more code-level detail for engineering-adjacent roles, more customer impact framing for GTM roles
