"""Check recorded lab resource measurements against configured budgets.

This is not field CWV certification. Missing measurements fail closed.
"""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def violations(measurement, budget):
    limits = {name: value * 1000 for name, value in budget["compressedKB"].items()}
    limits["requests"] = budget["initialRequestsWithoutAds"]
    profile = measurement.get("profile")
    if profile not in budget["profiles"]:
        return ["Unrecognized or missing measurement profile"]
    required = ["html", "themeCSS", "themeJS", "initialFonts", "requests"]
    if profile.startswith("mobile"):
        required += ["initialMobileTransfer", "mobileLCPImage"]
    else:
        required += ["desktopLCPImage"]
    if profile.endswith("if-configured"):
        return ["Ads profile requires verified provider-specific review"]
    errors = []
    for name in required:
        value = measurement.get(name)
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            errors.append(f"{name}: missing or invalid measurement")
        elif value > limits[name]:
            errors.append(f"{name}: {value} exceeds {limits[name]}")
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("measurement", type=Path)
    args = parser.parse_args()
    budget = json.loads((ROOT / "config/performance-budget.json").read_text())
    measurement = json.loads(args.measurement.read_text())
    errors = violations(measurement, budget)
    if errors:
        for error in errors:
            print(error)
        raise SystemExit(1)
    print("Recorded resource budget PASS; field data and release approval remain separate.")


if __name__ == "__main__":
    main()
