# C|P-RMM 17-Step Workflow Guide
## ComplianceForge version 2025.2

This guide provides detailed prompts, questions, and decision criteria for each step of the C|P-RMM workflow. Use it when walking a user through a full risk assessment engagement.

---

## Phase 1: Establish Foundations

### Step 1 — Select Risk Management Principles

**Goal:** Align the risk program with a recognized framework.

**Ask the user:**
- "Which risk management standard does your organization align to, or is required to align to?"
- "Do you have existing compliance obligations that dictate a specific framework?"

**Options:**

| Framework | Reference | Best For |
|-----------|-----------|----------|
| NIST | SP 800-37, SP 800-39, IR 8286 | U.S. federal, defense, critical infrastructure |
| ISO 31010 | ISO/IEC 31010 | International or enterprise-level |
| COSO 2019 | COSO ERM Framework | Publicly traded / financial sector |
| OMB A-123 | OMB Circular A-123 | U.S. federal civilian agencies |

**Output:** Documented framework alignment in the Risk Management Program (RMP).

---

### Step 2 — Establish Management, Technology & Business Dependencies

This step has three parallel workstreams. Work through each.

#### 2a — Risk Management Dependencies

**Questions to ask:**
- "Has the organization defined an acceptable risk threshold?"
- "Is there a POA&M or risk register already in place?"
- "How are risk levels communicated to management tiers?"
- "Who has risk authority at each management level?"

**Required outputs:**
- Defined acceptable risk threshold
- OL and IE definitions agreed upon
- Risk levels defined
- POA&M or risk register established
- Risk authority mapped per management tier

#### 2b — Technology Dependencies

**Questions to ask:**
- "Do you have an accurate hardware and software asset inventory?"
- "Are network diagrams and Data Flow Diagrams (DFDs) current?"
- "Do you understand the technology dependencies that affect operations (e.g., cloud, SaaS, OT/IoT)?"
- "What do vulnerability assessment results look like currently?"

**Required outputs:**
- Current hardware/software inventory
- Current network diagrams
- Current DFDs
- Technology dependency map
- Consistent control implementation status

#### 2c — Business Dependencies

**Questions to ask:**
- "Are policies and standards documented and enforced?"
- "Is there a data classification scheme in place? What constitutes 'crown jewels'?"
- "Does the organization have a Supply Chain Risk Management (SCRM) program?"
- "Are personnel assigned to risk management roles trained and competent?"

**Required outputs:**
- Documented and enforced policies/standards
- Data classification scheme with crown jewels identified
- SCRM program in place
- Trained risk management personnel

---

### Step 3 — Formalize Risk Practices

**Goal:** Produce or verify a Risk Management Program (RMP) document.

**The RMP should answer:**
- **Who** is responsible for risk management decisions?
- **What** risks and controls are in scope?
- **Why** does this risk program exist (regulatory, contractual, business drivers)?
- **When** are risk assessments performed (schedule/triggers)?
- **How** are risks identified, assessed, treated, and monitored?

**Ask:**
- "Does a formal RMP document exist? If not, do you want to create one?"
- "Is SCRM specifically addressed in your risk management documentation?"

---

## Phase 2: Build Catalogs

### Step 4 — Develop the Risk Catalog

**Goal:** Enumerate all possible risks affecting the entity.

**Ask:**
- "What types of risks are most relevant to your organization? (cyber, privacy, operational, third-party, physical, natural)"
- "Are there industry-specific risks (healthcare, financial, defense, utility)?"

**Risk catalog entry format:**
```
Risk ID:        [R-001]
Risk Category:  [e.g., Cyber / Privacy / Physical / Operational]
Risk Statement: [Threat exploits vulnerability, causing impact to asset]
Affected Assets:[list of systems, data, or processes]
Applicable Controls: [mapped SCF or other control IDs]
```

---

### Step 5 — Develop the Threat Catalog

**Goal:** Identify natural and man-made threats that affect cybersecurity and data protection.

**Common threat categories to discuss:**
- Adversarial: malicious insiders, hackers, nation-state actors, organized crime
- Environmental: natural disasters (flood, fire, earthquake), power loss
- Structural/Technical: hardware failure, software bugs, supply chain compromise
- Human: unintentional errors, social engineering victims

**Ask:**
- "What are your most credible threat actors based on industry and geography?"
- "Have you experienced or nearly experienced any incidents recently?"
- "Is your threat model primarily external, internal, or both?"

---

### Step 6 — Develop the Controls Catalog

**Goal:** Map applicable controls to statutory, regulatory, and contractual obligations.

**Recommended approach:** Use the Secure Controls Framework (SCF) which provides:
- Built-in control weighting values (1–10)
- Alignment to 100+ frameworks (NIST, ISO, HIPAA, PCI-DSS, SOC 2, etc.)
- Controls written in question format for easier assessment

**Ask:**
- "What compliance frameworks or regulations are you required to meet?"
- "Are you using SCF or another controls catalog?"
- "Do you need to map controls to specific regulatory citations?"

---

### Step 7 — Define CMM Target per Control

**Goal:** Define "what right looks like" for each control using the C|P-CMM.

**Ask:**
- "What is the organization's target maturity level overall?"
- "Are there specific high-priority controls where you aim for CMM 4 or 5?"

**CMM levels reminder:**
- CMM 0–1: Ad hoc / not performed → no risk reduction credit
- CMM 2: Processes are planned and tracked → 10% reduction
- CMM 3: Well defined, standardized → 30% reduction
- CMM 4: Metrics-driven → 40% reduction
- CMM 5: Continuously improving → 50% reduction

---

## Phase 3: Assess

### Step 8 — Establish SPRE Context (SSPP)

**Goal:** Define the Security Protection Risk Environment (SPRE) — the scope of the assessment.

**The SSPP should document:**

| Component | Details to Capture |
|-----------|-------------------|
| Background | General description, statutory/regulatory requirements, applicable contracts, stakeholders |
| System Environment | Hardware/software in use, geo-location, IAM overview, network boundaries |
| Supply Chain | Third-party dependencies, ongoing maintenance/support |

**Ask:**
- "What system, process, or business unit is in scope for this assessment?"
- "Where is data processed and stored (on-premise, cloud, multi-region)?"
- "Who are the internal and external stakeholders?"

---

### Step 9 — Select Assessment Rigor Level

**Goal:** Choose the depth and assurance level of the assessment.

| Level | Label | Assurance | Appropriate When |
|-------|-------|-----------|-----------------|
| 1 | Standard | Low | Internal reviews, early-stage assessments, lower-risk systems |
| 2 | Enhanced | Moderate | Annual assessments, moderate-risk systems, regulatory baseline |
| 3 | Comprehensive | High | High-risk systems, regulatory certification, third-party audits |

**Ask:**
- "Is this assessment for internal use, regulatory compliance, or third-party certification?"
- "What is the sensitivity level of the data and systems in scope?"

---

### Step 10 — Apply Assessment Objectives (AOs)

**Goal:** Use objective criteria to evaluate whether each control is implemented and operating as intended.

**Ask:**
- "Are you using SCF Assessment Objectives, or a custom set?"
- "For each control, what evidence exists that the control is in place?"

**Finding categories:**
- **Satisfactory** — Control meets all AOs
- **Not Applicable** — Control is not relevant to this scope
- **Compensating Control** — An alternative control addresses the same risk
- **Deficient** — Control is absent, partial, or not operating effectively

---

### Step 11 — Apply Assessment Method

**For each control, choose one or more:**

| Method | Description | Example |
|--------|-------------|---------|
| **Examine** | Review documentation, configs, logs | Policy review, configuration screenshot |
| **Interview** | Speak with personnel | Ask security admin about patch procedures |
| **Test** | Technical verification | Run vulnerability scan, attempt access |

**Assessment methodologies:**
- **MPIT** (Manual Point in Time) — Human-performed, snapshot
- **APIT** (Automated Point in Time) — Tool-driven, snapshot
- **AEHR** (Automated Evidence with Human Review) — Continuous monitoring with analyst review

---

### Step 12 — Determine Risk (Calculate Scores)

**For each identified risk/finding:**

1. Assign OL (1–6) based on threat likelihood
2. Assign IE (1–6) based on potential impact
3. Calculate **Inherent Risk** = OL × IE → map to risk matrix for level
4. Assign CW from control weighting
5. Assign ML based on current CMM level
6. Assign MF if mitigating controls exist outside the primary control
7. Calculate **Residual Risk** = OL × IE × CW × ML × MF → map to risk level bands

**Always show the full formula with substituted values.**

---

### Step 13 — Prioritize Risks

After scoring all risks, assign a remediation priority:

| Priority | Label | Trigger |
|----------|-------|---------|
| 1 | Emergency | Extreme or Severe residual risk; active exploitation possible |
| 2 | Elevated | High residual risk; significant gap |
| 3 | Standard | Moderate risk; manageable timeframe |

Low residual risks may not require remediation if within the acceptable risk threshold.

---

## Phase 4: Report & Decide

### Step 14 — Report on Conformity (ROC)

**Summarize findings into a conformity rating:**

| Rating | Description |
|--------|-------------|
| **Strictly Conforms** | All AOs satisfied; no gaps |
| **Conforms** | AOs satisfied with minor observations |
| **Significant Deficiency** | One or more controls are deficient; elevated risk |
| **Material Weakness** | Critical control failure; immediate action required |

**Ask:** "Who will receive this report, and in what format?"

---

### Step 15 — Identify Appropriate Management Audience

Match risk severity to management tier:

| Risk Level | Minimum Management Audience |
|------------|----------------------------|
| Extreme | Board of Directors (Tier 4) |
| Severe | Executive Management (Tier 3) |
| High | Senior Management (Tier 2) |
| Moderate | Line Management (Tier 1) |
| Low | Operational team; no escalation required |

---

### Step 16 — Management Determines Risk Treatment

**Present the options:**

| Option | Description | When to Use |
|--------|-------------|-------------|
| 1 — Reduce | Implement or improve controls to lower the risk | Risk is above threshold but addressable |
| 2 — Avoid | Eliminate the activity or asset causing the risk | Risk cannot be reduced enough; activity is discretionary |
| 3 — Transfer | Shift risk via insurance, contract, or outsourcing | Risk is financial; a third party can absorb it |
| 4 — Accept | Acknowledge and document the risk as within tolerance | Risk is within the acceptable threshold |

**Ask:** "Based on this risk level, which treatment option does management prefer?"

---

## Phase 5: Implement & Monitor

### Step 17 — Implement, Track, and Monitor

**Document risk status for each entry:**

| Status | Meaning |
|--------|---------|
| **Open (Unacceptable Risk)** | Risk is above threshold; active remediation in progress |
| **Open (Acceptable Risk)** | Risk is within threshold; accepted with documentation |
| **Closed** | Risk has been remediated or accepted after full treatment |

**POA&M and Risk Register should be:**
- Updated after each assessment
- Reviewed on a defined schedule (quarterly minimum for high/severe/extreme)
- Tied to a responsible owner and target completion date

**Continuous monitoring note:** Risk assessments are not one-time events. Triggers for reassessment include:
- New systems or significant changes
- New vulnerabilities discovered (CVE/NVD alerts)
- Incidents or near-misses
- Regulatory changes
- New third-party relationships
