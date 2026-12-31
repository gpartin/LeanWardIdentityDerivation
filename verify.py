"""Build the pinned Ward identity proof and check its axiom boundary."""

import re
import subprocess
import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    options = sys.argv[1:]
    subprocess.run(["lake", *options, "build"], cwd=root, check=True)
    report = subprocess.check_output(
        ["lake", *options, "build", "LeanWardIdentityDerivation.Audit"],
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


if __name__ == "__main__":
    main()
