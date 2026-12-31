"""Build the pinned Ward identity proof and check its axiom boundary."""

import re
import subprocess
import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    options = sys.argv[1:]
    subprocess.run(["lake", *options, "build", "LeanWardIdentityDerivation", "LeanWardIdentityDerivation.Audit"], cwd=root, check=True)
    report = subprocess.check_output(
        ["lake", *options, "env", "lean", "-DwarningAsError=true", "LeanWardIdentityDerivation/Audit.lean"],
        cwd=root,
        encoding="utf-8",
    )
    axioms = re.findall(r"depends on axioms: \[([^\]]*)\]", report)
    checked = len(axioms) + report.count("does not depend on any axioms")
    expected = (root / "LeanWardIdentityDerivation" / "Audit.lean").read_text(
        encoding="utf-8-sig"
    ).count("#print axioms ")
    if checked != expected:
        raise SystemExit(f"Expected {expected} axiom reports, found {checked}")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    for group in axioms:
        unexpected = {name.strip() for name in group.split(",")} - allowed
        if unexpected:
            raise SystemExit(f"Unexpected axioms: {sorted(unexpected)}")
    print(report, end="")
    audit = subprocess.check_output(
        ["lake", *options, "env", "lean", "-DwarningAsError=true", "ProofAudit.lean"],
        cwd=root, encoding="utf-8",
    )
    expected_modules = {"LeanWardIdentityDerivation"} | {
        "LeanWardIdentityDerivation." + f.stem
        for f in (root / "LeanWardIdentityDerivation").glob("*.lean")
    }
    audited_modules = set(re.findall(r"CHECKED_MODULE (LeanWardIdentityDerivation[\w.]*)", audit))
    if audited_modules != expected_modules:
        raise SystemExit(f"Unexpected module audit coverage: {audited_modules ^ expected_modules}")
    print(audit, end="")
    print("WARD_IDENTITY_AUDIT_PASS")


if __name__ == "__main__":
    main()
