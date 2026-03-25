Using the C|P-RMM framework, help me document a risk register entry. Collect the risk ID, threat description, asset affected, OL, IE, CW, ML, MF, inherent score, residual score, risk level, current controls, and recommended treatment.

**Fields to collect for each entry:**

| Field | Description |
|-------|-------------|
| Risk ID | Unique identifier (e.g., RISK-001) |
| Threat | Description of the threat scenario |
| Asset | System, data, or process affected |
| OL | Occurrence Likelihood (1–6) |
| IE | Impact Effect (1–6) |
| CW | Control Weighting (1–10, from SCF) |
| ML | Maturity Level value (0.5–1.0, mapped from CMM 0–5) |
| MF | Mitigating Factors (0.5–1.0) |
| Inherent Score | OL × IE |
| Inherent Level | Risk level from matrix (Low/Moderate/High/Severe/Extreme) |
| Residual Score | OL × IE × CW × ML × MF |
| Residual Level | Risk level from residual range table |
| Current Controls | Controls already in place |
| Treatment | Recommended action: Reduce / Avoid / Transfer / Accept |
| Owner | Responsible party |
| Target Date | Target remediation date (for open risks) |
| Status | Open-Unacceptable / Open-Acceptable / Closed |

Output the completed entry in the standard risk register table format and offer to generate a POA&M entry if the risk is open.
