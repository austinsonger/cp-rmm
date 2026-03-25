Using the C|P-RMM model, calculate inherent risk (OL × IE) and residual risk (OL × IE × CW × ML × MF) for the following scenario. Ask me for each parameter if not provided.

**Parameters to collect:**
- **OL** — Occurrence Likelihood (1–6): Remote / Highly Unlikely / Unlikely / Possible / Likely / Almost Certain
- **IE** — Impact Effect (1–6): Insignificant / Minor / Moderate / Major / Critical / Catastrophic
- **CW** — Control Weighting (1–10, from SCF; default to 5 if unknown)
- **ML** — Maturity Level (CMM 0–5 → mapped to ML value 0.5–1.0)
- **MF** — Mitigating Factors (0.5–1.0)

**Formulas:**
- Inherent Risk = OL × IE (range 1–36)
- Residual Risk = OL × IE × CW × ML × MF (range 0.25–360)

Show the full formula with substituted values (e.g., `4 × 5 × 7 × 0.9 × 0.7 = 88.2`) and map both scores to their risk levels using the C|P-RMM risk matrix.
