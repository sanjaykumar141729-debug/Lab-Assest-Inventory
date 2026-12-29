from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

INPUT = ROOT / "data/original/practice-data.csv"
TEMPLATE = ROOT / "data/original/validation-template.csv"

REGISTER = ROOT / "output/asset-register.csv"
VALIDATION = ROOT / "validation/validation-results.csv"
COMPLETED = ROOT / "validation/completed-validation-template.csv"

REQUIRED = [
    "event_id", "asset", "service",
    "severity", "event_type", "decision"
]


def validate(data):
    missing = [c for c in REQUIRED if c not in data.columns]

    if missing:
        return ["Missing columns: " + ", ".join(missing)]

    if data.empty:
        return ["Input contains no records"]

    errors = []

    for col in REQUIRED:
        if data[col].isna().any():
            errors.append("Missing values in " + col)

        if data[col].astype(str).str.strip().eq("").any():
            errors.append("Blank values in " + col)

    if data["event_id"].duplicated().any():
        errors.append("Duplicate event IDs found")

    return errors


def create_register(data):
    rows = []

    for asset, group in data.groupby("asset", sort=True):
        rows.append({
            "asset_id": asset,
            "owner": "Not provided in source data",
            "event_count": len(group),
            "services": "; ".join(sorted(group["service"].unique())),
            "severity": "; ".join(sorted(group["severity"].unique())),
            "event_types": "; ".join(sorted(group["event_type"].unique())),
            "decisions": "; ".join(sorted(group["decision"].unique()))
        })

    return pd.DataFrame(rows)


def run_tests(data):
    errors = validate(data)

    normal_pass = (
        not errors
        and len(data) == 24
        and data["asset"].nunique() == 3
    )

    empty_errors = validate(data.iloc[0:0].copy())
    empty_pass = "Input contains no records" in empty_errors

    duplicate = pd.concat(
        [data, data.iloc[[0]]],
        ignore_index=True
    )
    duplicate_errors = validate(duplicate)

    duplicate_pass = (
        "Duplicate event IDs found" in duplicate_errors
    )

    return pd.DataFrame([
        {
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "Accept 24 records and identify 3 assets",
            "observed": f"{len(data)} records, {data['asset'].nunique()} assets",
            "pass_fail": "PASS" if normal_pass else "FAIL",
            "evidence": "output/asset-register.csv"
        },
        {
            "test_id": "T02",
            "test_case": "Empty input",
            "expected": "Reject empty dataset",
            "observed": "; ".join(empty_errors),
            "pass_fail": "PASS" if empty_pass else "FAIL",
            "evidence": "Synthetic empty-input test"
        },
        {
            "test_id": "T03",
            "test_case": "Duplicate event ID",
            "expected": "Reject duplicate event IDs",
            "observed": "; ".join(duplicate_errors),
            "pass_fail": "PASS" if duplicate_pass else "FAIL",
            "evidence": "Synthetic duplicate test"
        }
    ])


def main():
    print("\nStarting Lab Asset Inventory...\n")

    if not INPUT.exists():
        raise FileNotFoundError(f"Missing input: {INPUT}")

    if not TEMPLATE.exists():
        raise FileNotFoundError(f"Missing template: {TEMPLATE}")

    data = pd.read_csv(INPUT, dtype=str)

    errors = validate(data)
    if errors:
        raise ValueError("; ".join(errors))

    register = create_register(data)
    results = run_tests(data)

    REGISTER.parent.mkdir(parents=True, exist_ok=True)
    VALIDATION.parent.mkdir(parents=True, exist_ok=True)

    register.to_csv(REGISTER, index=False)
    results.to_csv(VALIDATION, index=False)

    template = pd.read_csv(TEMPLATE, dtype=str)

    if len(template) != len(results):
        raise ValueError(
            "Validation template row count does not match test count"
        )

    for col in ["expected", "observed", "pass_fail", "evidence"]:
        template[col] = results[col].values

    template.to_csv(COMPLETED, index=False)

    print("PROJECT COMPLETED")
    print("Total records:", len(data))
    print("Unique assets:", data["asset"].nunique())

    print("\nASSET REGISTER")
    print(register.to_string(index=False))

    print("\nVALIDATION RESULTS")
    print(results.to_string(index=False))

    print("\nAll output files generated successfully!")


if __name__ == "__main__":
    main()
