# C|P-RMM Scoring Reference Tables
## ComplianceForge version 2025.2

Quick reference for all scoring factors used in the C|P-RMM.

---

## Occurrence Likelihood (OL) — Scale 1–6

| Score | Color | Label | Probability Range | Description |
|-------|-------|-------|-------------------|-------------|
| 6 | 🔴 | Almost Certain | >99% | Virtual certainty the event will occur under normal business conditions |
| 5 | 🔴 | Likely | 70–99% | Likely to expect the event to occur under normal business conditions |
| 4 | 🟠 | Possible | 25–70% | Reasonable to expect the event could occur under normal business conditions |
| 3 | 🟡 | Unlikely | 10–25% | Unlikely to expect the event to occur under normal business conditions |
| 2 | 🟢 | Highly Unlikely | 1–10% | Highly-unlikely event |
| 1 | 🟢 | Remote | <1% | Theoretically possible; quantified as less than 1% chance of occurrence |

---

## Impact Effect (IE) — Scale 1–6

| Score | Color | Label | Description |
|-------|-------|-------|-------------|
| 6 | 🔴 | Catastrophic | Critical, long-term damage or service impact. Financial and reputational damage could be enough to ruin the business. |
| 5 | 🔴 | Critical | Critical, short-term damage or service impact. Financial and reputational damage could create noticeable loss of market share. |
| 4 | 🟠 | Major | Major damage or service impact. Extensive reputational and financial impact, but not enough to ruin the business. |
| 3 | 🟡 | Moderate | Noticeable damage or service impact. Harmful reputational and financial impact, but not enough to ruin the business. |
| 2 | 🟢 | Minor | Localized or minimal damage or service impact. Minor reputational and financial impact. |
| 1 | 🟢 | Insignificant | Little to no damage or service impact. No reputational or financial impact. |

---

## Control Weighting (CW) — Scale 1–10

| Range | Interpretation |
|-------|---------------|
| 9–10 | Foundational / highest-criticality controls |
| 7–8 | High-criticality controls |
| 5–6 | Medium-criticality controls (default if unknown) |
| 3–4 | Lower-criticality supporting controls |
| 1–2 | Minimal impact controls |

> SCF (Secure Controls Framework) provides built-in CW values for each control. When SCF mappings are available, use those. When not, default to 5 with a note.

---

## Maturity Level (ML) — CMM 0–5 → Multiplier 0.5–1.0

| CMM Level | Label | ML Multiplier | Meaning |
|-----------|-------|---------------|---------|
| 0 | Not Performed | **1.0** | No maturity credit at all |
| 1 | Performed Informally | **1.0** | Ad hoc; no maturity credit |
| 2 | Planned & Tracked | **0.9** | Beginning to formalize; 10% credit |
| 3 | Well Defined | **0.7** | Standardized; 30% credit |
| 4 | Quantitatively Controlled | **0.6** | Metrics-driven; 40% credit |
| 5 | Continuously Improving | **0.5** | World-class; 50% credit |

**Note:** CMM 0 and CMM 1 receive identical ML multipliers (1.0) — there is no maturity credit until a control reaches at least CMM 2. This is intentional: ad hoc practice provides no meaningful risk reduction.

---

## Mitigating Factors (MF) — Scale 0.5–1.0

| MF Value | Label | Risk Reduction |
|----------|-------|----------------|
| 1.0 | N/A — Not Required | N/A |
| 1.0 | No Mitigating Factors Available | 0% |
| 0.9 | Minimal Impact Reduction (Occurrence and/or Impact) | 10% |
| 0.7 | Moderate Impact Reduction (Occurrence and/or Impact) | 30% |
| 0.5 | Significant Impact Reduction (Occurrence and/or Impact) | 50% |

---

## Risk Level Bands

### Inherent Risk Matrix (OL × IE → Risk Level)

|  | IE=1 Insignificant | IE=2 Minor | IE=3 Moderate | IE=4 Major | IE=5 Critical | IE=6 Catastrophic |
|--|--|--|--|--|--|--|
| **OL=6 Almost Certain** | Moderate | Moderate | High | High | Extreme | Extreme |
| **OL=5 Likely** | Low | Moderate | High | High | Severe | Extreme |
| **OL=4 Possible** | Low | Moderate | Moderate | High | Severe | Severe |
| **OL=3 Unlikely** | Low | Low | Moderate | Moderate | High | Severe |
| **OL=2 Highly Unlikely** | Low | Low | Low | Moderate | Moderate | High |
| **OL=1 Remote** | Low | Low | Low | Low | Moderate | Moderate |

### Residual Risk Bands (Numerical Score Ranges)

| Risk Level | Score Range | Color |
|------------|-------------|-------|
| Low | 0.25 – 36 | 🟢 |
| Moderate | >36 – 108 | 🟡 |
| High | >108 – 198 | 🟠 |
| Severe | >198 – 288 | 🔴 |
| Extreme | >288 – 360 | 🔴 |

---

## CVSS 3.0 to IE Mapping

Use this when NVD/vulnerability scan data is available as an input to the risk assessment:

| CVSS 3.0 | Range | Suggested IE | Notes |
|----------|-------|--------------|-------|
| Critical | 9.0–10.0 | 5–6 | Context-dependent: use 6 for mission-critical exposed assets |
| High | 7.0–8.9 | 4–5 | Consider exploitability and data sensitivity |
| Medium | 4.0–6.9 | 3–4 | Review asset criticality before assigning |
| Low | 0.1–3.9 | 1–2 | Usually minor; verify data exposure |
| None | 0.0 | 1 | No impact expected |

---

## Risk Treatment Options

| # | Option | When to Use |
|---|--------|-------------|
| 1 | **Reduce** (mitigate) | Risk is above acceptable threshold but actionable |
| 2 | **Avoid** | Risk cannot be reduced enough; eliminate the activity |
| 3 | **Transfer** | Risk can be shifted to a third party (e.g., insurance, vendor SLA) |
| 4 | **Accept** | Residual risk falls within the entity's acceptable risk threshold |

---

## Risk Priority Levels

| Priority | Label | Meaning |
|----------|-------|---------|
| 1 | Emergency | Immediate action required |
| 2 | Elevated | Timely action required |
| 3 | Standard | Scheduled remediation acceptable |

---

## Assessment Finding Categories

| Finding | Description |
|---------|-------------|
| Satisfactory | Control is implemented and operating as intended |
| Not Applicable | Control does not apply to this system/context |
| Compensating Control | Alternative control is in place |
| Deficient | Control is missing, incomplete, or not operating effectively |

### Conformity Report (ROC) Levels

| Level | Description |
|-------|-------------|
| Strictly Conforms | Fully meets all assessment objectives |
| Conforms | Meets objectives with minor observations |
| Significant Deficiency | Gap that needs remediation; elevated risk |
| Material Weakness | Serious gap; immediate remediation required |

---

## Management Tier Reference

| Tier | Audience | Risk Scope |
|------|----------|------------|
| 1 | Line Management | Operational / team-level risks |
| 2 | Senior Management | Departmental / program-level risks |
| 3 | Executive Management | Organizational / strategic risks |
| 4 | Board of Directors | Enterprise-wide / fiduciary risks |
