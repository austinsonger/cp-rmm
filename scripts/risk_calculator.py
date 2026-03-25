#!/usr/bin/env python3
"""
C|P-RMM Risk Calculator
Cybersecurity & Data Privacy Risk Management Model — version 2025.2
ComplianceForge / Secure Controls Framework (SCF)

Usage:
    python risk_calculator.py                  # Interactive mode
    python risk_calculator.py --json '{...}'   # JSON input mode (see below)

JSON input format:
    {
        "ol": 4,        # Occurrence Likelihood (1-6)
        "ie": 5,        # Impact Effect (1-6)
        "cw": 7,        # Control Weighting (1-10)  [optional, default=5]
        "ml": 3,        # Maturity Level CMM (0-5)  [optional, default=1]
        "mf": 0.7       # Mitigating Factor (0.5-1.0) [optional, default=1.0]
    }
"""

import argparse
import json
import sys

# ─────────────────────────────────────────────────────────
# Lookup tables
# ─────────────────────────────────────────────────────────

OL_LABELS = {
    6: "Almost Certain (>99%)",
    5: "Likely (70-99%)",
    4: "Possible (25-70%)",
    3: "Unlikely (10-25%)",
    2: "Highly Unlikely (1-10%)",
    1: "Remote (<1%)",
}

IE_LABELS = {
    6: "Catastrophic",
    5: "Critical",
    4: "Major",
    3: "Moderate",
    2: "Minor",
    1: "Insignificant",
}

ML_VALUES = {
    0: 1.0,
    1: 1.0,
    2: 0.9,
    3: 0.7,
    4: 0.6,
    5: 0.5,
}

ML_LABELS = {
    0: "Not Performed",
    1: "Performed Informally",
    2: "Planned & Tracked",
    3: "Well Defined",
    4: "Quantitatively Controlled",
    5: "Continuously Improving",
}

MF_LABELS = {
    1.0: "No Mitigating Factors (0% reduction)",
    0.9: "Minimal Impact Reduction (10%)",
    0.7: "Moderate Impact Reduction (30%)",
    0.5: "Significant Impact Reduction (50%)",
}

VALID_MF_VALUES = [1.0, 0.9, 0.7, 0.5]

# Inherent risk matrix (OL rows 1-6, IE cols 1-6) → risk level label
# Using the SP-RMM risk matrix from the C|P-RMM document
INHERENT_RISK_MATRIX = {
    # (OL, IE): risk_level
    (1, 1): "Low",    (1, 2): "Low",      (1, 3): "Low",      (1, 4): "Low",      (1, 5): "Moderate", (1, 6): "Moderate",
    (2, 1): "Low",    (2, 2): "Low",      (2, 3): "Low",      (2, 4): "Moderate", (2, 5): "Moderate", (2, 6): "High",
    (3, 1): "Low",    (3, 2): "Low",      (3, 3): "Moderate", (3, 4): "Moderate", (3, 5): "High",     (3, 6): "Severe",
    (4, 1): "Low",    (4, 2): "Moderate", (4, 3): "Moderate", (4, 4): "High",     (4, 5): "Severe",   (4, 6): "Severe",
    (5, 1): "Low",    (5, 2): "Moderate", (5, 3): "High",     (5, 4): "High",     (5, 5): "Severe",   (5, 6): "Extreme",
    (6, 1): "Moderate",(6,2): "Moderate", (6, 3): "High",     (6, 4): "High",     (6, 5): "Extreme",  (6, 6): "Extreme",
}


# ─────────────────────────────────────────────────────────
# Core calculation functions
# ─────────────────────────────────────────────────────────

def get_ml_value(cmm_level: int) -> float:
    """Convert CMM maturity level (0-5) to ML multiplier."""
    if cmm_level not in ML_VALUES:
        raise ValueError(f"CMM level must be 0-5, got {cmm_level}")
    return ML_VALUES[cmm_level]


def calculate_inherent_risk(ol: int, ie: int) -> dict:
    """
    Calculate inherent (raw, unmitigated) risk.
    Formula: OL × IE
    """
    if not (1 <= ol <= 6):
        raise ValueError(f"OL must be 1-6, got {ol}")
    if not (1 <= ie <= 6):
        raise ValueError(f"IE must be 1-6, got {ie}")

    score = ol * ie
    level = INHERENT_RISK_MATRIX.get((ol, ie), "Unknown")

    return {
        "formula": f"{ol} × {ie}",
        "score": score,
        "level": level,
        "ol_label": OL_LABELS[ol],
        "ie_label": IE_LABELS[ie],
    }


def calculate_residual_risk(ol: int, ie: int, cw: int, ml: int, mf: float) -> dict:
    """
    Calculate residual (weighted, mitigated) risk.
    Formula: OL × IE × CW × ML × MF
    """
    if not (1 <= ol <= 6):
        raise ValueError(f"OL must be 1-6, got {ol}")
    if not (1 <= ie <= 6):
        raise ValueError(f"IE must be 1-6, got {ie}")
    if not (1 <= cw <= 10):
        raise ValueError(f"CW must be 1-10, got {cw}")
    if ml not in ML_VALUES:
        raise ValueError(f"ML (CMM level) must be 0-5, got {ml}")
    if mf not in VALID_MF_VALUES:
        raise ValueError(f"MF must be one of {VALID_MF_VALUES}, got {mf}")

    ml_value = get_ml_value(ml)
    score = ol * ie * cw * ml_value * mf
    level = get_residual_risk_level(score)

    return {
        "formula": f"{ol} × {ie} × {cw} × {ml_value} × {mf}",
        "score": round(score, 4),
        "level": level,
        "ol_label": OL_LABELS[ol],
        "ie_label": IE_LABELS[ie],
        "cw": cw,
        "ml_label": ML_LABELS[ml],
        "ml_value": ml_value,
        "mf_label": MF_LABELS.get(mf, f"Custom ({mf})"),
    }


def get_residual_risk_level(score: float) -> str:
    """Map a residual risk score to a risk level."""
    if score <= 36:
        return "Low"
    elif score <= 108:
        return "Moderate"
    elif score <= 198:
        return "High"
    elif score <= 288:
        return "Severe"
    else:
        return "Extreme"


def get_risk_level_color(level: str) -> str:
    """Return an ANSI color code for the risk level (for terminal output)."""
    colors = {
        "Low": "\033[92m",       # green
        "Moderate": "\033[93m",  # yellow
        "High": "\033[38;5;208m",  # orange
        "Severe": "\033[91m",    # red
        "Extreme": "\033[95m",   # magenta
    }
    return colors.get(level, "\033[0m")


RESET = "\033[0m"
BOLD = "\033[1m"


# ─────────────────────────────────────────────────────────
# Interactive mode
# ─────────────────────────────────────────────────────────

def prompt_ol() -> int:
    print(f"\n{BOLD}Occurrence Likelihood (OL){RESET}")
    for score in range(6, 0, -1):
        print(f"  {score} — {OL_LABELS[score]}")
    while True:
        try:
            val = int(input("Enter OL score (1-6): ").strip())
            if 1 <= val <= 6:
                return val
            print("  ✗ Must be 1–6.")
        except ValueError:
            print("  ✗ Enter a number.")


def prompt_ie() -> int:
    print(f"\n{BOLD}Impact Effect (IE){RESET}")
    for score in range(6, 0, -1):
        print(f"  {score} — {IE_LABELS[score]}")
    while True:
        try:
            val = int(input("Enter IE score (1-6): ").strip())
            if 1 <= val <= 6:
                return val
            print("  ✗ Must be 1–6.")
        except ValueError:
            print("  ✗ Enter a number.")


def prompt_cw() -> int:
    print(f"\n{BOLD}Control Weighting (CW){RESET}")
    print("  SCF built-in weights range 1 (low criticality) to 10 (highest criticality).")
    print("  If unknown, use 5 as a neutral default.")
    while True:
        try:
            val = int(input("Enter CW (1-10): ").strip())
            if 1 <= val <= 10:
                return val
            print("  ✗ Must be 1–10.")
        except ValueError:
            print("  ✗ Enter a number.")


def prompt_ml() -> int:
    print(f"\n{BOLD}Maturity Level (CMM 0–5){RESET}")
    for lvl in range(6):
        print(f"  {lvl} — {ML_LABELS[lvl]}  (ML multiplier: {ML_VALUES[lvl]})")
    while True:
        try:
            val = int(input("Enter CMM level (0-5): ").strip())
            if 0 <= val <= 5:
                return val
            print("  ✗ Must be 0–5.")
        except ValueError:
            print("  ✗ Enter a number.")


def prompt_mf() -> float:
    print(f"\n{BOLD}Mitigating Factor (MF){RESET}")
    for mf_val in sorted(MF_LABELS.keys(), reverse=True):
        print(f"  {mf_val} — {MF_LABELS[mf_val]}")
    while True:
        try:
            val = float(input("Enter MF (1.0 / 0.9 / 0.7 / 0.5): ").strip())
            if val in VALID_MF_VALUES:
                return val
            print(f"  ✗ Must be one of {VALID_MF_VALUES}.")
        except ValueError:
            print("  ✗ Enter a decimal number.")


def print_results(inherent: dict, residual: dict) -> None:
    print(f"\n{'='*60}")
    print(f"{BOLD}C|P-RMM RISK CALCULATION RESULTS{RESET}")
    print(f"{'='*60}")

    # Inherent Risk
    i_color = get_risk_level_color(inherent["level"])
    print(f"\n{BOLD}INHERENT RISK{RESET}  (raw, unmitigated)")
    print(f"  Formula : OL × IE = {inherent['formula']}")
    print(f"  Score   : {inherent['score']}")
    print(f"  Level   : {i_color}{BOLD}{inherent['level']}{RESET}")

    # Residual Risk
    r_color = get_risk_level_color(residual["level"])
    print(f"\n{BOLD}RESIDUAL RISK{RESET}  (weighted, after controls)")
    print(f"  Formula : OL × IE × CW × ML × MF")
    print(f"          = {residual['formula']}")
    print(f"  Score   : {residual['score']}")
    print(f"  Level   : {r_color}{BOLD}{residual['level']}{RESET}")

    # Parameters used
    print(f"\n{BOLD}Parameters{RESET}")
    print(f"  OL  : {inherent['ol_label']}")
    print(f"  IE  : {inherent['ie_label']}")
    print(f"  CW  : {residual['cw']} (control criticality weight)")
    print(f"  ML  : {residual['ml_label']} → multiplier {residual['ml_value']}")
    print(f"  MF  : {residual['mf_label']}")
    print(f"{'='*60}\n")


def run_interactive():
    print(f"\n{BOLD}C|P-RMM Risk Calculator — ComplianceForge version 2025.2{RESET}")
    print("This calculator computes both inherent and residual risk scores.")
    print("─" * 60)

    ol = prompt_ol()
    ie = prompt_ie()
    cw = prompt_cw()
    ml = prompt_ml()
    mf = prompt_mf()

    inherent = calculate_inherent_risk(ol, ie)
    residual = calculate_residual_risk(ol, ie, cw, ml, mf)
    print_results(inherent, residual)


def run_json_mode(json_str: str):
    try:
        data = json.loads(json_str)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}", file=sys.stderr)
        sys.exit(1)

    ol = int(data["ol"])
    ie = int(data["ie"])
    cw = int(data.get("cw", 5))
    ml = int(data.get("ml", 1))
    mf = float(data.get("mf", 1.0))

    inherent = calculate_inherent_risk(ol, ie)
    residual = calculate_residual_risk(ol, ie, cw, ml, mf)

    output = {
        "inherent_risk": {
            "formula": f"OL × IE = {inherent['formula']}",
            "score": inherent["score"],
            "level": inherent["level"],
        },
        "residual_risk": {
            "formula": f"OL × IE × CW × ML × MF = {residual['formula']}",
            "score": residual["score"],
            "level": residual["level"],
        },
        "parameters": {
            "ol": ol,
            "ol_label": inherent["ol_label"],
            "ie": ie,
            "ie_label": inherent["ie_label"],
            "cw": cw,
            "ml": ml,
            "ml_label": residual["ml_label"],
            "ml_value": residual["ml_value"],
            "mf": mf,
            "mf_label": residual["mf_label"],
        }
    }
    print(json.dumps(output, indent=2))


# ─────────────────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="C|P-RMM Risk Calculator (ComplianceForge v2025.2)"
    )
    parser.add_argument(
        "--json",
        metavar="JSON_STRING",
        help='JSON input: \'{"ol":4,"ie":5,"cw":7,"ml":3,"mf":0.7}\'',
    )
    args = parser.parse_args()

    if args.json:
        run_json_mode(args.json)
    else:
        run_interactive()