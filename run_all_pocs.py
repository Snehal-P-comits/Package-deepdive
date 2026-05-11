#!/usr/bin/env python3
"""
Run all Proof of Concepts (POCs) in sequence.

This script executes all four POCs that demonstrate different aspects of
understanding the requests package internals.
"""

import subprocess
import sys
from pathlib import Path


def run_poc(poc_number: int, poc_path: str, poc_name: str) -> bool:
    """
    Run a single POC and report results.

    Args:
        poc_number: The POC number (1-4)
        poc_path: The module path to the POC
        poc_name: Human-readable name of the POC

    Returns:
        True if the POC ran successfully, False otherwise
    """
    print(f"\n{'='*60}")
    print(f"Running POC{poc_number}: {poc_name}")
    print(f"{'='*60}\n")

    try:
        result = subprocess.run(
            [sys.executable, "-m", poc_path],
            cwd=Path(__file__).parent,
            capture_output=False,
            check=True,
        )
        print(f"\n✓ POC{poc_number} completed successfully\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ POC{poc_number} failed with exit code {e.returncode}\n")
        return False
    except Exception as e:
        print(f"\n✗ POC{poc_number} encountered an error: {e}\n")
        return False


def main():
    """Run all POCs and report overall results."""
    print("\n" + "="*60)
    print("Package Deepdive - Running All POCs")
    print("="*60)

    pocs = [
        (1, "compatible.POC1_direct_invocation.main", "Direct Invocation"),
        (2, "compatible.POC2_failure_testing.main", "Failure Testing"),
        (3, "compatible.POC3_real_version_testing.main", "Real Version Testing"),
        (4, "compatible.POC4_import_tracing.main", "Import Tracing"),
    ]

    results = []
    for poc_number, poc_path, poc_name in pocs:
        success = run_poc(poc_number, poc_path, poc_name)
        results.append((poc_number, poc_name, success))

    # Print summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60 + "\n")

    all_passed = True
    for poc_number, poc_name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"POC{poc_number} ({poc_name}): {status}")
        if not success:
            all_passed = False

    print("\n" + "="*60)
    if all_passed:
        print("✓ All POCs completed successfully!")
        print("="*60 + "\n")
        return 0
    else:
        print("✗ Some POCs failed. Check the output above for details.")
        print("="*60 + "\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
