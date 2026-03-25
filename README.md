# C|P-RMM

Cybersecurity and Data Privacy Risk Management Model assets for the C|P-RMM workflow (v2025.2).

This repository provides:
- A reusable skill definition for AI-assisted risk analysis.
- Prompt-ready command files for common risk workflows.
- Reference documentation for scoring, workflow steps, and data schemas.
- A Python risk calculator for inherent and residual risk scoring.

## What Problem This Solves

C|P-RMM helps teams score and prioritize cybersecurity and privacy risks in a repeatable way by combining:
- Inherent risk (raw exposure)
- Residual risk (exposure after control strength, maturity, and mitigations)

Use this repo to standardize risk calculations, generate risk register entries, and guide full assessments.

## Core Risk Formulas

Inherent risk:

```text
Inherent Risk = OL x IE
Range: 1-36
```

Residual risk:

```text
Residual Risk = OL x IE x CW x ML x MF
Range: 0.25-360
```

Where:
- OL = Occurrence Likelihood (1-6)
- IE = Impact Effect (1-6)
- CW = Control Weighting (1-10)
- ML = Maturity Level multiplier (mapped from CMM 0-5)
- MF = Mitigating Factor (1.0, 0.9, 0.7, 0.5)

## Repository Layout

```text
cp-rmm/
  SKILL.md                     # Primary skill definition and full model guidance
  cp-rmm.skill                 # Packaged skill artifact
  benchmark.md                 # Skill benchmark summary
  commands/
    risk-calc.md               # Prompt for scoring a scenario
    risk-assess.md             # Prompt for end-to-end assessment workflow
    risk-register.md           # Prompt for risk register entry creation
    risk-treatment.md          # Prompt for treatment decision support
  references/
    scoring-tables.md          # OL/IE/CW/ML/MF tables and risk bands
    workflow-guide.md          # Detailed 17-step C|P-RMM workflow
    schemas.md                 # JSON schemas for calculator/report outputs
  scripts/
    risk_calculator.py         # Interactive + JSON CLI risk calculator
  evals/
    evals.json                 # Evaluation definitions
    eval_metadata*.json        # Evaluation metadata snapshots
    timing*.json               # Timing/performance snapshots
```

## Quick Start

### 1) Run the risk calculator (interactive)

```bash
python3 scripts/risk_calculator.py
```

The script will prompt for OL, IE, CW, ML, and MF, then print:
- Inherent score and level
- Residual score and level
- Parameter labels used in the calculation

### 2) Run with JSON input

```bash
python3 scripts/risk_calculator.py --json '{"ol":4,"ie":5,"cw":7,"ml":3,"mf":0.7}'
```

Example output shape:
- inherent_risk.formula, score, level
- residual_risk.formula, score, level
- parameters (labels + normalized values)

### 3) Import in Python code

```python
from scripts.risk_calculator import (
    calculate_inherent_risk,
    calculate_residual_risk,
    get_residual_risk_level,
)
```

## Risk Level Mapping (Residual)

Residual score bands:
- Low: 0.25-36
- Moderate: >36-108
- High: >108-198
- Severe: >198-288
- Extreme: >288-360

For full inherent matrix and scoring details, see:
- references/scoring-tables.md

## Using the Prompt Commands

The files under commands/ are reusable prompts you can use in Claude Code, Copilot Chat, or other assistant workflows.

- commands/risk-calc.md: Compute inherent and residual risk for one scenario.
- commands/risk-assess.md: Run a complete assessment and output a risk register.
- commands/risk-register.md: Build a structured risk register entry.
- commands/risk-treatment.md: Select Reduce/Avoid/Transfer/Accept with rationale.

## End-to-End Assessment Flow

Use references/workflow-guide.md when running a complete engagement. It follows the C|P-RMM 17-step flow:
1. Establish foundations
2. Build catalogs (risk, threat, controls, CMM target)
3. Assess and score
4. Report and determine treatment
5. Implement and continuously monitor

## Data Models and Integration

If you need machine-readable outputs for GRC tooling or automation, start with:
- references/schemas.md

This includes example schemas for:
- Calculator input/output
- Risk register entries
- POA&M entries
- Full assessment report output

## Notes

- The calculator enforces valid value ranges and supported MF values.
- If CW, ML, or MF are omitted in JSON mode, defaults are applied:
  - CW = 5
  - ML = 1 (CMM level 1)
  - MF = 1.0
- CMM levels 0 and 1 both map to ML = 1.0 (no maturity credit).

## Benchmark Snapshot

Current benchmark summary is captured in benchmark.md.

At the time of the latest run:
- With skill: 100% pass rate
- Without skill: 63% pass rate
- Tradeoff: higher latency/token usage with improved quality

## License and Ownership

Use according to your organization policies and ComplianceForge licensing terms for associated methodology content.
