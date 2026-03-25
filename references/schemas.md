# C|P-RMM JSON Schemas
## ComplianceForge version 2025.2

These schemas define the structured data formats used by the C|P-RMM skill for risk calculations, risk register entries, POA&M documentation, and assessment outputs. Use these when generating machine-readable outputs or integrating with GRC tools.

---

## Risk Calculation Input

Used as input to `scripts/risk_calculator.py --json '...'` or when requesting a risk score programmatically.

```json
{
  "ol": 4,
  "ie": 5,
  "cw": 7,
  "ml": 3,
  "mf": 0.7
}
```

**Fields:**

| Field | Type | Range | Required | Description |
|-------|------|--------|----------|-------------|
| `ol` | integer | 1–6 | Yes | Occurrence Likelihood (1=Remote, 6=Almost Certain) |
| `ie` | integer | 1–6 | Yes | Impact Effect (1=Insignificant, 6=Catastrophic) |
| `cw` | integer | 1–10 | No (default 5) | Control Weighting from SCF |
| `ml` | integer | 0–5 | No (default 1) | CMM Maturity Level (0=Not Performed, 5=Continuously Improving) |
| `mf` | float | 0.5, 0.7, 0.9, 1.0 | No (default 1.0) | Mitigating Factor (1.0=none, 0.5=significant reduction) |

---

## Risk Calculation Output

Returned by `scripts/risk_calculator.py --json '...'`

```json
{
  "inherent_risk": {
    "formula": "OL × IE = 4 × 5",
    "score": 20,
    "level": "High"
  },
  "residual_risk": {
    "formula": "OL × IE × CW × ML × MF = 4 × 5 × 7 × 0.7 × 0.7",
    "score": 68.6,
    "level": "Moderate"
  },
  "parameters": {
    "ol": 4,
    "ol_label": "Possible (25-70%)",
    "ie": 5,
    "ie_label": "Critical",
    "cw": 7,
    "ml": 3,
    "ml_label": "Well Defined",
    "ml_value": 0.7,
    "mf": 0.7,
    "mf_label": "Moderate Impact Reduction (30%)"
  }
}
```

**Risk level values:** `"Low"` | `"Moderate"` | `"High"` | `"Severe"` | `"Extreme"`

---

## Risk Register Entry

A single entry in a risk register. Used when producing structured risk register outputs.

```json
{
  "risk_id": "R-001",
  "risk_category": "Cyber",
  "threat_description": "Ransomware attack encrypts EHR systems, disrupting patient care",
  "asset_affected": "Electronic Health Records (EHR) System",
  "data_types": ["PHI", "PD"],
  "current_controls": [
    "Offline backups performed nightly",
    "EDR deployed on all endpoints",
    "User security awareness training"
  ],
  "scores": {
    "ol": 5,
    "ol_label": "Likely",
    "ie": 6,
    "ie_label": "Catastrophic",
    "cw": 8,
    "ml": 3,
    "ml_label": "Well Defined",
    "ml_value": 0.7,
    "mf": 0.7,
    "mf_label": "Moderate Impact Reduction (offline backups)",
    "inherent_score": 30,
    "inherent_level": "Extreme",
    "residual_score": 117.6,
    "residual_level": "High"
  },
  "priority": "Priority 2 - Elevated",
  "risk_treatment": "Reduce",
  "recommended_actions": [
    "Implement immutable backup solution",
    "Deploy network segmentation to isolate EHR segment",
    "Enable application allowlisting on EHR servers"
  ],
  "responsible_party": "CISO / IT Security Team",
  "target_completion_date": "2026-06-30",
  "status": "Open - Unacceptable Risk",
  "notes": "CVSS not applicable; threat is scenario-based"
}
```

**Field reference:**

| Field | Type | Values / Notes |
|-------|------|----------------|
| `risk_id` | string | Unique identifier, e.g. `R-001` |
| `risk_category` | string | `Cyber`, `Privacy`, `Operational`, `Physical`, `Third-Party`, `Supply Chain` |
| `data_types` | array | See sensitive data types below |
| `priority` | string | `Priority 1 - Emergency`, `Priority 2 - Elevated`, `Priority 3 - Standard` |
| `risk_treatment` | string | `Reduce`, `Avoid`, `Transfer`, `Accept` |
| `status` | string | `Open - Unacceptable Risk`, `Open - Acceptable Risk`, `Closed` |

---

## POA&M Entry

Plan of Action & Milestones entry for a specific finding or weakness.

```json
{
  "poam_id": "POAM-001",
  "risk_id": "R-001",
  "finding_source": "Annual Cybersecurity Risk Assessment",
  "assessment_date": "2026-03-01",
  "weakness_description": "No network segmentation isolating EHR system from general corporate LAN, increasing ransomware lateral movement risk",
  "conformity_rating": "Significant Deficiency",
  "related_controls": ["NET-04", "NET-06", "IR-01"],
  "inherent_risk": {
    "score": 30,
    "level": "Extreme",
    "formula": "OL(5) × IE(6) = 30"
  },
  "residual_risk": {
    "score": 117.6,
    "level": "High",
    "formula": "OL(5) × IE(6) × CW(8) × ML(0.7) × MF(0.7) = 117.6"
  },
  "priority": "Priority 2 - Elevated",
  "recommended_action": "Implement VLAN segmentation to isolate EHR environment; deploy firewall ACLs to restrict lateral movement",
  "responsible_party": "Network Engineering / CISO",
  "resources_required": "Firewall policy update, managed switch configuration, 80 engineering hours",
  "scheduled_completion": "2026-06-30",
  "milestones": [
    { "milestone": "Network segmentation design approved", "target_date": "2026-04-15", "status": "Planned" },
    { "milestone": "Firewall ACLs implemented and tested", "target_date": "2026-05-31", "status": "Planned" },
    { "milestone": "Post-implementation validation complete", "target_date": "2026-06-30", "status": "Planned" }
  ],
  "status": "Open - Unacceptable Risk",
  "management_audience": "Tier 2 - Senior Management",
  "last_updated": "2026-03-24"
}
```

**Conformity rating values:** `"Strictly Conforms"` | `"Conforms"` | `"Significant Deficiency"` | `"Material Weakness"`

---

## Full Risk Assessment Output

Top-level schema for a complete risk assessment report (collection of risk register entries plus metadata).

```json
{
  "assessment_metadata": {
    "assessment_id": "RA-2026-001",
    "assessment_type": "Cybersecurity Risk Assessment",
    "assessment_date": "2026-03-24",
    "assessor": "Internal Security Team",
    "scope": "EHR System and supporting infrastructure",
    "risk_framework": "NIST SP 800-37 / C|P-RMM v2025.2",
    "cmm_target": 3,
    "acceptable_risk_threshold": "Moderate (<=108)",
    "assessment_rigor": "Level 2 - Enhanced (Moderate Assurance)",
    "sspp_reference": "SSPP-EHR-v2.1"
  },
  "risks": [
    { "$ref": "Risk Register Entry schema above" }
  ],
  "summary": {
    "total_risks": 5,
    "by_residual_level": {
      "Extreme": 0,
      "Severe": 1,
      "High": 2,
      "Moderate": 2,
      "Low": 0
    },
    "by_priority": {
      "Priority 1 - Emergency": 0,
      "Priority 2 - Elevated": 3,
      "Priority 3 - Standard": 2
    },
    "by_treatment": {
      "Reduce": 3,
      "Avoid": 0,
      "Transfer": 1,
      "Accept": 1
    },
    "risks_above_threshold": 3,
    "risks_within_threshold": 2
  },
  "conformity_rating": "Significant Deficiency",
  "management_briefing": {
    "audience_tier": "Tier 2 - Senior Management",
    "key_findings": [
      "3 of 5 risks exceed the acceptable risk threshold",
      "Highest priority: network segmentation gap (POAM-001)"
    ],
    "recommended_treatment_summary": "Reduce 3 risks through control improvements; Transfer 1 via cyber insurance; Accept 1 low residual risk"
  }
}
```

**Assessment type values:**
`"Cybersecurity Risk Assessment"` | `"Third-Party Risk Assessment"` | `"DPIA"` | `"BIA"` | `"PIA"` | `"C-SCRA"`

---

## Sensitive / Regulated Data Types Reference

Use these standardized labels in `data_types` arrays throughout all schemas:

| Label | Full Name | Primary Regulation |
|-------|-----------|-------------------|
| `CUI` | Controlled Unclassified Information | NIST SP 800-171 / CMMC |
| `FCI` | Federal Contract Information | FAR 52.204-21 |
| `PD` | Personal Data (general) | GDPR, state privacy laws |
| `PII` | Personally Identifiable Information | NIST SP 800-122, US agencies |
| `PHI` | Protected Health Information | HIPAA (45 CFR § 160.103) |
| `ePHI` | Electronic PHI | HIPAA Security Rule |
| `CHD` | Cardholder Data | PCI DSS |
| `IP` | Intellectual Property | WTO / trade secret law |
| `ACPI` | Attorney-Client Privilege Information | ABA Model Rules 1.6(c) |
| `FERPA` | Student Educational Records | 34 CFR § 99.3 |
| `EAR` | Export Administration Regulations data | 15 CFR § 730-774 |
| `ITAR` | International Traffic in Arms Regulations | 22 CFR §§ 120-130 |
| `CII` | Critical Infrastructure Information | 6 U.S.C. 131(3) |

---

## Assessment Scores Reference (Compact)

For quick reference when populating schema fields:

```json
{
  "ol_values":  { "Remote": 1, "Highly Unlikely": 2, "Unlikely": 3, "Possible": 4, "Likely": 5, "Almost Certain": 6 },
  "ie_values":  { "Insignificant": 1, "Minor": 2, "Moderate": 3, "Major": 4, "Critical": 5, "Catastrophic": 6 },
  "ml_values":  { "0": 1.0, "1": 1.0, "2": 0.9, "3": 0.7, "4": 0.6, "5": 0.5 },
  "mf_values":  { "none": 1.0, "minimal": 0.9, "moderate": 0.7, "significant": 0.5 },
  "residual_levels": {
    "Low":      "0.25 to 36",
    "Moderate": ">36 to 108",
    "High":     ">108 to 198",
    "Severe":   ">198 to 288",
    "Extreme":  ">288 to 360"
  }
}
```
